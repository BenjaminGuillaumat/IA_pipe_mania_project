from typing import List, Tuple

# Dictionnaire des ouvertures des pièces
PIECE_OPENINGS = {
    0: [[0, 0, 0, 0]],  # Padding
    1: [[1, 1, 1, 1]] * 4,  # Pièce 1 (identique sous toutes les rotations)
    2: [[0, 0, 0, 0]] * 4,  # Pièce 2 (aucune ouverture)
    3: [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 1]],  # Pièce 3
    4: [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]],  # Pièce 4
    5: [[1, 0, 1, 0], [0, 1, 0, 1]] * 2,  # Pièce 5
    6: [[1, 1, 0, 1], [1, 1, 1, 0], [0, 1, 1, 1], [1, 0, 1, 1]],  # Pièce 6
    7: [[0, 1, 0, 0]],  # Entrée
    8: [[0, 0, 0, 1]],  # Sortie
}

NB_PIECE = 6
NB_ROTATION = 4

# Direction
NB_DIRECTION = 4
HAUT = 0
DROITE = 1
BAS = 2
GAUCHE = 3

# Définitions de type pour une meilleure lisibilité

Grid = List[List[Tuple[int, int, int]]]
GridWrapper = Tuple[int,Grid]
Cell = Tuple[int, int, int]

def get_type(cell: Cell) -> int:
    """ Permet de récupérer le type d'une pièce """
    return cell[0]

def get_rotation(cell: Cell) -> int:
    """ Permet de récupérer la rotation d'une pièce """
    return cell[1]

def get_openings(cell: Cell) -> int:
    """ Permet de récupérer le nombre d'ouvertures d'une pièce """
    return cell[2]

def return_opening(piece: int, rotation: int, direction: int) -> int:
    """ Retourne l'état d'ouverture (1 ou 0) pour une pièce donnée """
    return PIECE_OPENINGS[piece][rotation][direction]

def get_size(grid: Grid) -> tuple[int, int]:
    """ Retourne un tuple nb_lignes, nb_colonnes """
    return (len(grid), len(grid[0]))

def get_grid(gridwraper : GridWrapper) :
    return gridwraper[1]

def get_grid_indice(gridwraper : GridWrapper):
    return gridwraper[0]

def get_neighbors(grid, i, j) -> tuple[Cell, Cell, Cell, Cell]:
    """Récupération des voisins dans l'ordre ci-après: HAUT, DROITE, BAS, GAUCHE"""
    return grid[i - 1][j], grid[i][j + 1],  grid[i + 1][j], grid[i][j - 1] 
    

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