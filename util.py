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


def get_virtual_neighbor(grid, i: int, j: int, direction: int, size) -> Cell:
    """Retourne la cellule voisine (réelle ou virtuelle) pour une direction donnée."""
    rows, cols = size
    # Coordonnées des voisins pour chaque direction
    neighbors = {
        HAUT: (i - 1, j),
        DROITE: (i, j + 1),
        BAS: (i + 1, j),
        GAUCHE: (i, j - 1),
    }

    ni, nj = neighbors[direction]

    if direction == HAUT and i == 0: # On gère le bord du haut
        return (0, 0, 0)
    if direction == BAS and i == rows - 1: # On gère le bord du bas
        return (0, 0, 0)
    if direction == GAUCHE and j == 0: # On gère le bord de gauche ET l'entrée d'eau
        return (7, 0, 0) if i == 0 else (0, 0, 0)
    if direction == DROITE and j == cols - 1: # On gère le bord de gauche ET la sortie d'eau
        return (8, 0, 0) if i == rows - 1 else (0, 0, 0)

    return grid[ni][nj] #retourne la cellule normale si elle existe


def _update_openings_whole_grid(grid: Grid) -> Grid:
    """ Met à jour le nombre d'ouvertures de chaque cellule de la grille en considérant des bords implicites """

    updated_grid = [row[:] for row in grid]  # Copie de la grille
    size = get_size(grid)

    for i in range(len(grid)):
        for j in range(len(grid[0])):
            cell = grid[i][j]
            piece = get_type(cell)
            rotation = get_rotation(cell)

            openings_current_cell = [
                return_opening(piece, rotation, 0),  # Haut
                return_opening(piece, rotation, 1),  # Droite
                return_opening(piece, rotation, 2),  # Bas
                return_opening(piece, rotation, 3)  # Gauche
            ]

            # adjacent_cells = [
            #     get_virtual_neighbor(grid,i, j, direction) for direction in range(NB_DIRECTION)
            # ]

            adjacent_cells = [
                get_virtual_neighbor(grid, i, j, 0, size),
                get_virtual_neighbor(grid, i, j, 1, size),
                get_virtual_neighbor(grid, i, j, 2, size),
                get_virtual_neighbor(grid, i, j, 3, size)
            ]

            openings = sum(
                openings_current_cell[direction] ^ return_opening(
                    get_type(adjacent_cells[direction]),
                    get_rotation(adjacent_cells[direction]),
                    (direction + 2) % 4
                )
                for direction in range(NB_DIRECTION)
            )

            updated_grid[i][j] = (piece, rotation, openings)

    return updated_grid

def _update_openings(grid: Grid,i,j) -> Grid:
    """ Met à jour le nombre d'ouvertures de chaque cellule de la grille en considérant des bords implicites """
    size = get_size(grid)

    updated_grid = [row[:] for row in grid]  # Copie de la grille

    updated_grid_size = get_size(updated_grid)

    test = ((i,j),(i-1,j),(i,j+1),(i+1,j),(i,j-1))

    for (indice_ligne,indice_column) in test:

        if (0 <= indice_ligne < updated_grid_size[0]) and (
                0 <= indice_column < updated_grid_size[1]):

            cell = updated_grid[indice_ligne][indice_column]
            piece = get_type(cell)
            rotation = get_rotation(cell)


            openings_current_cell = [
                return_opening(piece, rotation, 0),  # Haut
                return_opening(piece, rotation, 1),  # Droite
                return_opening(piece, rotation, 2),  # Bas
                return_opening(piece, rotation, 3)  # Gauche
            ]

            adjacent_cells = [
                get_virtual_neighbor(grid,indice_ligne, indice_column, 0, size),
                get_virtual_neighbor(grid, indice_ligne, indice_column, 1, size),
                get_virtual_neighbor(grid, indice_ligne, indice_column, 2, size),
                get_virtual_neighbor(grid, indice_ligne, indice_column, 3, size)
            ]

            openings = sum(
                openings_current_cell[direction] ^ return_opening(
                    get_type(adjacent_cells[direction]),
                    get_rotation(adjacent_cells[direction]),
                    (direction + 2) % 4
                )
                for direction in range(NB_DIRECTION)
            )

            updated_grid[indice_ligne][indice_column] = (piece, rotation, openings)

    return updated_grid
