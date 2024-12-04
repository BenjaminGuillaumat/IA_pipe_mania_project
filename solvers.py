import copy
import random
from typing import TypeVar, Callable, Tuple, List, Optional

from resolve import create_positions_to_process, _is_terminal_state, _update_openings, create_boolean_grid, \
    all_true_boolean_grid, safe_adjacente_cell, list_possible_rotation, possible_rotations_edge
from util import StateWrapper, get_state, get_size, get_type, get_openings, get_rotation, GAUCHE, BAS, DROITE, HAUT, \
    COIN_BAS_GAUCHE, COIN_HAUT_DROITE, COIN_BAS_DROITE, COIN_HAUT_GAUCHE

State = TypeVar('State')
Description = TypeVar('Description')
Cost = TypeVar('Cost')
Transition = Tuple[Description, State, Cost]
Solution = List[Transition]


def backtracking_solver(transformations: Callable[[State], List[Transition]],
                        isFinal: Callable[[State], bool],
                        state: State) -> Optional[State]:
    """
    A backtracking solver that stops as soon as a solution is found and directly returns the final grid (state).

    :param transformations: The function that returns the successors of a given state.
    :param isFinal: A predicate that determines whether a state is a solution.
    :param state: A state from which to explore the state graph of the problem.
    :return: The final state (grid) if a solution is found, or None if no solution exists.
    """
    if isFinal(state): # if the current state is a solution
        return get_state(state)

    for (_, next_state, _) in transformations(state):
        result = backtracking_solver(transformations, isFinal, next_state)
        if result is not None:
            return result

    return None



def pruning_solver_80_percent(wrap_state: StateWrapper) -> State:
    """ Solveur utilisant un élagage qui permet de fixer rapidement environ 80% des pièces de la grille.
    Les 20% restants utilise une méthode de recherche """
    state = get_state(wrap_state)
    test_tentatives = []
    nb_l, nb_col = get_size(state)
    boolean_grid = create_boolean_grid(state)
    copy_boolean_grid = None
    n = 0
    tentative = None
    # while not (new_is_terminal_state(boolean_grid) or _is_terminal_state(state)):
    while not (all_true_boolean_grid(boolean_grid)):
        for i in range(nb_l):
            for j in range(nb_col):
                if boolean_grid[i][j] == False:

                    current_cell = state[i][j]
                    piece_type = get_type(current_cell)
                    list_safe_adjacente_cell = safe_adjacente_cell(i, j, boolean_grid, nb_l, nb_col)

                    possible_rotation = list_possible_rotation(nb_l, nb_col, state, i, j, piece_type,
                                                               list_safe_adjacente_cell)

                    # print(possible_rotation)

                    if len(possible_rotation) == 1: # Si on sait la rotation a mettre , on fixe la piece
                        state[i][j] = (piece_type, possible_rotation[0], 0)
                        boolean_grid[i][j] = True
                        n = 0
                    else:
                        if n == 5: # si ca fais plus de 5 fois que rien de change, on fait une tentative
                            if (i,j) not in test_tentatives :
                                copy_boolean_grid = copy.deepcopy(boolean_grid)
                                pop = possible_rotation.pop(0)
                                tentative = (i, j, possible_rotation)
                                state[i][j] = (piece_type, pop, 0)
                                boolean_grid[i][j] = True
                                test_tentatives.append((i,j))
                                n = 0

                        else:
                            if len(possible_rotation) == 0: # Quand on remarque que on a mal fixé notre tentative
                                boolean_grid = copy_boolean_grid
                                n = 0
                                break

                            state[i][j] = (piece_type, random.choice(possible_rotation), 0)
                            # TODO : Vérifier si len est null alors on à pris une mauvaise rotation donc faut tester
                            #  avec une autre rotation de la meme piece jusqu'à avoir la bonne rotation
        n = n + 1

        # show_state(boolean_grid)
        # draw(state)

    return state


########## SOLVEUR HEURISTIQUE OUVERTURES DES PIECES + ELAGAGE EN FIXANT CERTAINES PIECES TRIVIALES  ##########

def heuristic_openings_with_pruning_solver(wrap_state: StateWrapper):
    """ Solveur utilisant l'heuristique du nombre d'ouverture des pièces et élagage fixant certaines pièces triviales"""
    state = get_state(wrap_state)
    positions_to_process = create_positions_to_process(state)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(state)
    while not _is_terminal_state(state):
        for i in range(nb_l):
            for j in range(nb_col):
                if (i, j) in positions_to_process:
                    cell = state[i][j]
                    type2 = get_type(cell)
                    opening = get_openings(cell)
                    rotation = get_rotation(cell)

                    # Mettre l'entrée et la sortie à jour

                    if (i, j) == (0, 0):
                        good_rotation = possible_rotations_edge(type2, COIN_HAUT_GAUCHE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == nb_l - 1 and j == nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, COIN_BAS_DROITE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == 0 and j == nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, COIN_HAUT_DROITE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == nb_l - 1 and j == 0:
                        good_rotation = possible_rotations_edge(type2, COIN_BAS_GAUCHE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == 0 and j != 0 and j != nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, HAUT)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif j == nb_col - 1 and i != 0 and i != nb_l - 1:
                        good_rotation = possible_rotations_edge(type2, DROITE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == nb_l - 1 and j != 0 and j != nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, BAS)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif j == 0 and i != 0 and i != nb_l - 1:
                        good_rotation = possible_rotations_edge(type2, GAUCHE)
                        if len(good_rotation) == 1:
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


######## SOLVER AVEC ELAGAGE ########

def heuristic_openings_solver(wrap_state: StateWrapper) -> State:
    # se concentre sur la minimisation des ouvertures pour chaque pièce en utilisant une heuristique, sans élagage supplémentaire
    state = get_state(wrap_state)
    positions_to_process = create_positions_to_process(state)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(state)
    while not _is_terminal_state(state):
        for i in range(nb_l):
            for j in range(nb_col):
                if (i, j) in positions_to_process:
                    cell = state[i][j]
                    type2 = get_type(cell)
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

                    #     positions_to_process.remove((i,j))

                    state[i][j] = (get_type(cell), min[1], min[0])
                    state = _update_openings(state, i, j)
    return state


### SOLVEUR TEST 1 ###

def simple_edge_solver(wrap_state: StateWrapper):
    # approche simple pour gérer les bords et les coins, sans vérifier explicitement si les ouvertures des cellules sont complètement résolues avant de les retirer.
    state = get_state(wrap_state)
    positions_to_process = create_positions_to_process(state)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(state)
    while not _is_terminal_state(state):
        for i in range(nb_l):
            for j in range(nb_col):
                if (i, j) in positions_to_process:
                    cell = state[i][j]
                    type2 = get_type(cell)
                    opening = get_openings(cell)
                    rotation = get_rotation(cell)

                    # Mettre l'entrée et la sortie à jour

                    if (i, j) == (0, 0):
                        good_rotation = possible_rotations_edge(type2, COIN_HAUT_GAUCHE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == nb_l - 1 and j == nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, COIN_BAS_DROITE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == 0 and j == nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, COIN_HAUT_DROITE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == nb_l - 1 and j == 0:
                        good_rotation = possible_rotations_edge(type2, COIN_BAS_GAUCHE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == 0 and j != 0 and j != nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, HAUT)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif j == nb_col - 1 and i != 0 and i != nb_l - 1:
                        good_rotation = possible_rotations_edge(type2, DROITE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == nb_l - 1 and j != 0 and j != nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, BAS)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif j == 0 and i != 0 and i != nb_l - 1:
                        good_rotation = possible_rotations_edge(type2, GAUCHE)
                        if len(good_rotation) == 1:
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


### SOLVEUR TEST 2 ###

def refined_edge_solver(wrap_state: StateWrapper):
    # affine la gestion des bords et des coins en ajoutant une vérification pour s'assurer que les cellules sont entièrement résolues (avec zéro ouverture) avant de les retirer.
    state = get_state(wrap_state)
    positions_to_process = create_positions_to_process(state)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(state)
    while not _is_terminal_state(state):
        for i in range(nb_l):
            for j in range(nb_col):
                if (i, j) in positions_to_process:
                    cell = state[i][j]
                    type2 = get_type(cell)
                    opening = get_openings(cell)
                    rotation = get_rotation(cell)

                    # Mettre l'entrée et la sortie à jour

                    if (i, j) == (0, 0):
                        good_rotation = possible_rotations_edge(type2, COIN_HAUT_GAUCHE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == nb_l - 1 and j == nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, COIN_BAS_DROITE)
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        positions_to_process.remove((i, j))
                        continue

                    elif i == 0 and j == nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, COIN_HAUT_DROITE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == nb_l - 1 and j == 0:
                        good_rotation = possible_rotations_edge(type2, COIN_BAS_GAUCHE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        continue

                    elif i == 0 and j != 0 and j != nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, HAUT)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
                            positions_to_process.remove((i, j))
                        continue

                    elif j == nb_col - 1 and i != 0 and i != nb_l - 1:
                        good_rotation = possible_rotations_edge(type2, DROITE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
                            positions_to_process.remove((i, j))
                        continue

                    elif i == nb_l - 1 and j != 0 and j != nb_col - 1:
                        good_rotation = possible_rotations_edge(type2, BAS)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
                            positions_to_process.remove((i, j))
                        continue

                    elif j == 0 and i != 0 and i != nb_l - 1:
                        good_rotation = possible_rotations_edge(type2, GAUCHE)
                        if len(good_rotation) == 1:
                            positions_to_process.remove((i, j))
                        state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
                        state = _update_openings(state, i, j)
                        if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
                            positions_to_process.remove((i, j))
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


### SOLVER DE BASE FONCTIONNEL

def basic_rotation_optimization_solver(wrap_state: StateWrapper):
    # solveur basique qui applique des rotations pour minimiser les ouvertures sans heuristiques
    state = get_state(wrap_state)
    positions_to_process = create_positions_to_process(state)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(state)
    while not _is_terminal_state(state):
        for i in range(nb_l):
            for j in range(nb_col):
                if (i, j) in positions_to_process:
                    cell = state[i][j]
                    type2 = get_type(cell)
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

                    #     positions_to_process.remove((i,j))

                    state[i][j] = (get_type(cell), min[1], min[0])
                    state = _update_openings(state, i, j)
    return state
