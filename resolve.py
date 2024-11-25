import math
from typing import List
from util import PIECE_OPENINGS, Grid, GridWrapper, Cell, _update_openings, get_neighbors, get_openings, get_rotation, get_size, get_type, return_opening, get_grid, get_grid_indice
from generate import _create_padding,_delete_padding


def _is_terminal_state(wrap_grid: GridWrapper) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in get_grid(wrap_grid) for cell in row) # Vérifie si toutes les cellules de la grille ont 0 ouvertures


def _find_indices(grid: Grid, p):
    nb_l, nb_c = get_size(grid)
    row = p // nb_c
    col = p % nb_c
    if 0 <= row < nb_l and 0 <= col < nb_c:
        return (row, col)
    raise ValueError(f"p: {p} donne des indices en dehors de la matrice. Il n'y a plus de successeurs")

def _successors_of(wrap_grid: GridWrapper) -> list[GridWrapper]:
    """ Donne les prochaines grilles à visiter """
    grid = get_grid(wrap_grid)

    new_rotations = set([0, 1, 2, 3])
    successors = []
    try :
        i, j = _find_indices(grid, get_grid_indice(wrap_grid))
        cell: Cell = grid[i][j]
        current_type = get_type(cell)
        current_opening = get_openings(cell)
        for r in new_rotations:
            new_grid = [row.copy() for row in grid]
            new_grid[i][j] = (current_type, r, current_opening)
            update_openings_newgrid = _delete_padding(_update_openings(_create_padding(new_grid)))
            successors.append((get_grid_indice(wrap_grid)+1,update_openings_newgrid))
        return successors
    except :
        return []

def transformations(grid): 
    """ Méthode transformations pour le solveur naif """
    successors = _successors_of(grid)
    transitions = []
    action_indice = 0
    for state in successors:
        transitions.append((f"action-{action_indice}",state,1))
        action_indice += 1
    return transitions