import math
from util import PIECE_OPENINGS, Grid, Cell, get_openings, get_rotation, get_size, get_type, return_opening


def update_openings(grid: Grid) -> Grid:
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

                adjacent_cell = [
                    grid[i - 1][j],  # Haut
                    grid[i][j + 1],  # Droite
                    grid[i + 1][j],  # Bas
                    grid[i][j - 1]   # Gauche
                ]
                """
                Calcul du nombre d'ouverture d'une pièce :
                Pour cela, on regarde les deux côtés de chaqu'une des 4 faces de la cellule en question.
                On prend par convention 0 pour un côté fermé et 1 pour un côté ouvert
                On fait ensuite un XOR sur chacunes des quatres paires "d'ouverture/fermeture" de chaque face de la cellule
                Le résultat du XOR renvoie un 1 ou un 0 selon si le côté est ouvert ou fermé. 
                On somme ensuite les quatres résultats pour avoir le nombre d'ouvertures.
                """

                openings = sum(
                    openings_current_cell[direction] ^ return_opening(get_type(adjacent_cell[direction]), get_rotation(adjacent_cell[direction]), (direction + 2) % 4)
                    for direction in range(4)
                )

                updated_grid[i][j] = (piece, rotation, openings) # Modification du nombre d'ouverture de la cellule en question

    return updated_grid

def is_terminal_state(grid: Grid) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in grid for cell in row) #Vérifie si toutes les cellules de la grille ont 0 ouvertures

def _find_indices(grid: Grid, p):
    nb_l, nb_c = get_size(grid)
    row = p // nb_c
    col = p % nb_c
    if 0 <= row < nb_l and 0 <= col < nb_c:
        return (row, col)
    raise ValueError(f"p: {p} donne des indices en dehors de la matrice. Il n'y a plus de successeurs")

# Transition  = Tuple[Description, State, Cost]
def successors_of(grid: Grid, p: int) -> list[Grid]:
    """
    Donne les prochaines grilles à visiter
    p: profondeur actuel dans l'arbre
    """
    s = set([0, 1, 2, 3])
    successors = []
    i, j = _find_indices(grid, p)
    c: Cell = grid[i][j]
    current_r = get_rotation(c)
    current_type = get_type(c)
    current_opening = get_openings(c)
    successors.append(c)
    new_rotations = s.difference([current_r])
    for r in new_rotations:
        successors.append((current_type, r, current_opening))
    return successors