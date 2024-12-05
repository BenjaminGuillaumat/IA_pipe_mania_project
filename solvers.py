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
    Les 20% restants utilise une méthode de recherche basé sur des tentatives """
    state = get_state(wrap_state)
    test_tentatives = []
    nb_l, nb_col = get_size(state)
    boolean_grid = create_boolean_grid(state)
    copy_boolean_grid = None  # Sauvegarde de boolean_grid afin de revenir à cet état si on s'est trompé dans notre tentative
    tries = 0
    while not (all_true_boolean_grid(boolean_grid)):
        for i in range(nb_l):
            for j in range(nb_col):
                if boolean_grid[i][j] == False:  # On regarde que les cellules non encore fixées

                    current_cell = state[i][j]
                    piece_type = get_type(current_cell)
                    list_safe_adjacente_cell = safe_adjacente_cell(i, j, boolean_grid, nb_l, nb_col)

                    possible_rotation = list_possible_rotation(nb_l, nb_col, state, i, j, piece_type,
                                                               list_safe_adjacente_cell)

                    if len(possible_rotation) == 1:  # Si il n'y à qu'une rotation possible alors on fixe la pièce
                        state[i][j] = (piece_type, possible_rotation[0], 0)
                        boolean_grid[i][j] = True
                        tries = 0
                    else:
                        if tries == 5:  # Si cela fait plus de 5 fois qu'on parcours la grille sans changement, alors on fait une tentative
                            if (i, j) not in test_tentatives:
                                copy_boolean_grid = copy.deepcopy(boolean_grid) # On sauvegarde la boolean_grid avant de faire des changements
                                pop = possible_rotation.pop(0)
                                state[i][j] = (piece_type, pop, 0) # On met une pièce non fixée dans une rotation parmi les rotations possibles
                                boolean_grid[i][j] = True
                                test_tentatives.append((i,j))
                                tries = 0

                        else:
                            if len(possible_rotation) == 0: # Quand on se rend compte que ce n'étais pas la bonne solution, on va tester avec une autre rotation ou une autre pièce
                                boolean_grid = copy_boolean_grid
                                tries = 0
                                break

        tries += 1

    return state


### Simple Edge Solveur ###

def simple_edge_solveur(wrap_state: StateWrapper):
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
