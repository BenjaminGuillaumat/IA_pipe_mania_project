from multiprocessing.forkserver import connect_to_new_process
import random
from util import State, StateWrapper, Cell, get_openings, \
    get_size, \
    get_type, get_state, get_state_depth, _update_openings, get_rotation, _update_openings_whole_state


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


def our_solver(wrap_state : StateWrapper):
    state = get_state(wrap_state)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(state)
    while not _is_terminal_state(state):
        for i in range(nb_l):
            for j in range(nb_col):
                cell = state[i][j]
                opening = get_openings(cell)
                rotation = get_rotation(cell)
                min = (opening, rotation)
                for r in (rotations - {rotation}):
                    type1 = get_type(cell)
                    state[i][j] = (type1, r, opening)
                    state = _update_openings(state, i, j)
                    new_opening = get_openings(state[i][j])
                    if new_opening <= min[0]:
                        min = (new_opening, r)


                state[i][j] = (get_type(cell), min[1], min[0])
                state = _update_openings(state, i, j)
    return state




