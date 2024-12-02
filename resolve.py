from multiprocessing.forkserver import connect_to_new_process
import random
from util import State, StateWrapper, Cell, get_openings, \
    get_size, \
    get_type, get_state, get_state_depth, _update_openings, get_rotation, _update_openings_whole_state, \
    ROTATION_POSSIBLE, COIN_HAUT_GAUCHE, HAUT, COIN_HAUT_DROITE, DROITE, COIN_BAS_DROITE, COIN_BAS_GAUCHE, BAS, GAUCHE

from drawing import draw


def _is_terminal_state_wrap(wrap_state: StateWrapper) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in get_state(wrap_state) for cell in
               row)  # Vérifie si toutes les cellules de la grille ont 0 ouvertures

def _is_terminal_state(state: State) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in state for cell in row)  # Vérifie si toutes les cellules de la grille ont 0 ouvertures


def _find_indices(state: State, p):
    nb_l, nb_c = get_size(state)
    row = p // nb_c
    col = p % nb_c
    if 0 <= row < nb_l and 0 <= col < nb_c:
        return (row, col)
    raise ValueError(
        f"p: {p} donne des indices en dehors de la matrice. Il n'y a plus de "
        f"successeurs")


def _successors_of(wrap_state: StateWrapper) -> list[StateWrapper]:
    """ Donne les prochaines grilles à visiter avec moins d'appels à
    _update_openings. """
    state = get_state(wrap_state)
    state_depth = get_state_depth(wrap_state)

    try:
        i, j = _find_indices(state, state_depth)
        cell: Cell = state[i][j]
        current_type = get_type(cell)
        current_opening = get_openings(cell)

        # Calculer une fois les bases de la cellule modifiée
        successors = []
        for r in range(4):  # Boucle directement sur les rotations
            # Construire une nouvelle cellule avec la rotation appliquée
            new_cell = (current_type, r, current_opening)

            # Construire une nouvelle grille en modifiant uniquement cette cellule
            new_state = state[:]  # Copie de référence des lignes
            new_state[i] = state[i][:]  # Copie la ligne concernée
            new_state[i][j] = new_cell  # Remplace la cellule modifiée

            # Ajouter le successeur sans recalculer toutes les ouvertures
            successors.append((state_depth + 1, new_state))

        # Appeler _update_openings une seule fois après la génération des grilles
        updated_successors = [
            (state[0], _update_openings(state[1], i, j)) for state in
            successors
        ]

        return updated_successors

    except ValueError:  # Gérer les indices hors limite
        return []


def transformations(state):
    """ Méthode transformations pour le solveur naif """
    successors = _successors_of(state)
    transitions = []
    action_indice = 0
    for state in successors:
        transitions.append((f"action-{action_indice}", state, 1))
        action_indice += 1
    return transitions

def create_positions_to_process(state):
    res = []
    nb_l, nb_col = get_size(state)
    for i in range(nb_l):
        for j in range(nb_col):
            res.append((i,j))
    return res

def return_good_position(piece_type,wall_position):
    return ROTATION_POSSIBLE[piece_type][wall_position]


# def our_solver(wrap_state : StateWrapper):
#     state = get_state(wrap_state)
#     positions_to_process = create_positions_to_process(state)
#     rotations = {0, 1, 2, 3}
#     nb_l, nb_col = get_size(state)
#     while not _is_terminal_state(state):
#         for i in range(nb_l):
#             for j in range(nb_col):
#                 if (i,j) in positions_to_process:
#                     cell = state[i][j]
#                     type2 = get_type(cell)
#                     opening = get_openings(cell)
#                     rotation = get_rotation(cell)
#
#                     min = (opening, rotation)
#                     for r in (rotations - {rotation}):
#                         type1 = get_type(cell)
#                         state[i][j] = (type1, r, opening)
#                         state = _update_openings(state, i, j)
#                         new_opening = get_openings(state[i][j])
#                         if new_opening <= min[0]:
#                             min = (new_opening, r)
#
#                     #     positions_to_process.remove((i,j))
#
#                     state[i][j] = (get_type(cell), min[1], min[0])
#                     state = _update_openings(state, i, j)
#     return state


def our_solver(wrap_state : StateWrapper):
    state = get_state(wrap_state)
    positions_to_process = create_positions_to_process(state)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(state)
    while not _is_terminal_state(state):
        for i in range(nb_l):
            for j in range(nb_col):
                if (i,j) in positions_to_process:
                    cell = state[i][j]
                    type2 = get_type(cell)
                    opening = get_openings(cell)
                    rotation = get_rotation(cell)

                    # Mettre l'entrée et la sortie à jour

                    if (i, j) == (0, 0):
                        good_rotation = return_good_position(type2, COIN_HAUT_GAUCHE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == nb_l - 1 and j == nb_col - 1:
                        good_rotation = return_good_position(type2, COIN_BAS_DROITE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == 0 and j == nb_col - 1:
                        good_rotation = return_good_position(type2, COIN_HAUT_DROITE)
                        if len(good_rotation) == 1 :
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == nb_l - 1 and j == 0:
                        good_rotation = return_good_position(type2, COIN_BAS_GAUCHE)
                        if len(good_rotation) == 1 :
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == 0 and j != 0 and j != nb_col - 1:
                        good_rotation = return_good_position(type2, HAUT)
                        if len(good_rotation) == 1 :
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif j == nb_col - 1 and i != 0 and i != nb_l - 1 :
                        good_rotation = return_good_position(type2, DROITE)
                        if len(good_rotation) == 1 :
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == nb_l - 1 and j != 0 and j != nb_col - 1 :
                        good_rotation = return_good_position(type2, BAS)
                        if len(good_rotation) == 1 :
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif j == 0 and i != 0 and i != nb_l - 1 :
                        good_rotation = return_good_position(type2, GAUCHE)
                        if len(good_rotation) == 1 :
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    min = (opening, rotation)
                    for r in (rotations - {rotation}):
                        state[i][j] = (type2, r, opening)
                        state = _update_openings(state, i, j)
                        new_opening = get_openings(state[i][j])
                        if new_opening <= min[0]:
                            min = (new_opening, r)

                    #     positions_to_process.remove((i,j))

                    state[i][j] = (get_type(cell), min[1], min[0])
                    state = _update_openings(state, i, j)
            # draw(state)
    return state


# def our_solver(wrap_state : StateWrapper):
#     state = get_state(wrap_state)
#     positions_to_process = create_positions_to_process(state)
#     rotations = {0, 1, 2, 3}
#     nb_l, nb_col = get_size(state)
#     while not _is_terminal_state(state):
#         for i in range(nb_l):
#             for j in range(nb_col):
#                 if (i,j) in positions_to_process:
#                     cell = state[i][j]
#                     type2 = get_type(cell)
#                     opening = get_openings(cell)
#                     rotation = get_rotation(cell)
#
#                     # Mettre l'entrée et la sortie à jour
#
#                     if (i, j) == (0, 0):
#                         good_rotation = return_good_position(type2, COIN_HAUT_GAUCHE)
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == nb_l - 1 and j == nb_col - 1:
#                         good_rotation = return_good_position(type2, COIN_BAS_DROITE)
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == 0 and j == nb_col - 1:
#                         good_rotation = return_good_position(type2, COIN_HAUT_DROITE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif i == nb_l - 1 and j == 0:
#                         good_rotation = return_good_position(type2, COIN_BAS_GAUCHE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif i == 0 and j != 0 and j != nb_col - 1:
#                         good_rotation = return_good_position(type2, HAUT)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     elif j == nb_col - 1 and i != 0 and i != nb_l - 1 :
#                         good_rotation = return_good_position(type2, DROITE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i,j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == nb_l - 1 and j != 0 and j != nb_col - 1 :
#                         good_rotation = return_good_position(type2, BAS)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     elif j == 0 and i != 0 and i != nb_l - 1 :
#                         good_rotation = return_good_position(type2, GAUCHE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     min = (opening, rotation)
#                     for r in (rotations - {rotation}):
#                         state[i][j] = (type2, r, opening)
#                         state = _update_openings(state, i, j)
#                         new_opening = get_openings(state[i][j])
#                         if new_opening <= min[0]:
#                             min = (new_opening, r)
#
#                     #     positions_to_process.remove((i,j))
#
#                     state[i][j] = (get_type(cell), min[1], min[0])
#                     state = _update_openings(state, i, j)
#             # draw(state)
#     return state












