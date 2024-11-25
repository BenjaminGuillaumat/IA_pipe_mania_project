import math
from typing import List
from util import PIECE_OPENINGS, Grid, GridWrapper, Cell, get_neighbors, get_openings, get_rotation, get_size, get_type, return_opening, get_grid, get_grid_indice
from generate import _create_padding,_delete_padding
from Solver_Naive import Transition


def _update_openings(grid: Grid) -> Grid:
    """ Met à jour le nombre d'ouvertures de chaque cellule de la grille une fois les rotation de pièces effectuées """
    updated_grid = [row[:] for row in grid]  # Copie de la grille

    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[0]) - 1):

            cell = grid[i][j]
            piece = get_type(cell)
            rotation = get_rotation(cell)

            if piece not in (0, 7, 8):  # Prend pas en compte les bordures, l'entrée et la sortie d'eau
                openings_current_cell = [
                    return_opening(piece, rotation, 0),  # Haut
                    return_opening(piece, rotation, 1),  # Droite
                    return_opening(piece, rotation, 2),  # Bas
                    return_opening(piece, rotation, 3)   # Gauche
                ]

                adjacent_cell = [*get_neighbors(grid, i,j)]

                # Calcul du nombre d'ouverture d'une pièce :
                # Pour cela, on regarde les deux côtés de chaqu'une des 4 faces de la cellule en question.
                # On prend par convention 0 pour un côté fermé et 1 pour un côté ouvert
                # On fait ensuite un XOR sur chacunes des quatres paires "d'ouverture/fermeture" de chaque face de la cellule
                # Le résultat du XOR renvoie un 1 ou un 0 selon si le côté est ouvert ou fermé. 
                # On somme ensuite les quatres résultats pour avoir le nombre d'ouvertures.

                openings = sum(
                    openings_current_cell[direction] ^ return_opening(get_type(adjacent_cell[direction]), get_rotation(adjacent_cell[direction]), (direction + 2) % 4)
                    for direction in range(4)
                )

                updated_grid[i][j] = (piece, rotation, openings) # Modification du nombre d'ouverture de la cellule en question


    return updated_grid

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