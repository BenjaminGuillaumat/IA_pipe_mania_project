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

# Définitions de type pour une meilleure lisibilité

Grid = List[List[Tuple[int, int, int]]]
GridWraper = Tuple[int,Grid]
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

def get_grid(gridwraper : GridWraper) :
    return gridwraper[1]

def get_grid_indice(gridwraper : GridWraper) :
    return gridwraper[0]