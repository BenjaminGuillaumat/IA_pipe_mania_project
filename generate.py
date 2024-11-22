import random
from typing import List, Tuple

# Définitions de type pour une meilleure lisibilité
Grid = List[List[Tuple[int, int, int]]]
Cell = Tuple[int, int, int]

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

def get_type(cell: Cell) -> int:
    return cell[0]

def get_rotation(cell: Cell) -> int:
    return cell[1]

def get_openings(cell: Cell) -> int:
    return cell[2]

def return_opening(piece: int, rotation: int, direction: int) -> int:
    """Retourne l'état d'ouverture (1 ou 0) pour une pièce donnée."""
    return PIECE_OPENINGS[piece][rotation - 1][direction - 1]

def generate_random_rotation(cell: Cell) -> Cell:
    """Modifie la rotation d'une cellule aléatoirement."""
    return (get_type(cell), random.randint(1, 4), get_openings(cell))

def randomize_grid(grid: Grid) -> Grid:
    """Applique une rotation aléatoire à toutes les cellules sauf celles de padding."""
    return [[generate_random_rotation(cell) for cell in row] for row in grid]

def create_padding(grid: Grid) -> Grid:
    """Ajoute une bordure de padding autour de la grille."""
    width, height = len(grid[0]), len(grid)
    padded_grid = [[(0, 0, 0) for _ in range(width + 2)] for _ in range(height + 2)]

    # Copier les cellules existantes dans la grille avec un décalage
    for i in range(height):
        for j in range(width):
            padded_grid[i + 1][j + 1] = grid[i][j]

    # Ajouter les points d'entrée et de sortie
    padded_grid[1][0] = (7, 0, 0)  # Entrée
    padded_grid[height][width + 1] = (8, 0, 0)  # Sortie

    return padded_grid

def update_openings(grid: Grid) -> Grid:
    """Met à jour le nombre d'ouvertures autour de chaque cellule."""
    updated_grid = [row[:] for row in grid]  # Copie de la grille

    for i in range(1, len(grid) - 1):
        for j in range(1, len(grid[0]) - 1):

            cell = grid[i][j]
            piece = get_type(cell)
            rotation = get_rotation(cell)

            if piece not in (0, 7, 8):  # Ignorer padding, entrée, sortie
                openings_current_cell = [
                    return_opening(piece, rotation, 1),  # Haut
                    return_opening(piece, rotation, 2),  # Droite
                    return_opening(piece, rotation, 3),  # Bas
                    return_opening(piece, rotation, 4)   # Gauche
                ]

                # openings_adjacent_cell = [
                #     return_opening(get_t(top_cell), get_r(top_cell), 3),
                #     return_opening(get_t(right_cell), get_r(right_cell), 4),
                #     return_opening(get_t(bottom_cell), get_r(bottom_cell), 1),
                #     return_opening(get_t(left_cell), get_r(left_cell), 2)
                # ]

                adjacent_cell = [
                    grid[i - 1][j],  # Haut
                    grid[i][j + 1],  # Droite
                    grid[i + 1][j],  # Bas
                    grid[i][j - 1]   # Gauche
                ]

                # Calcul des ouvertures incompatibles
                openings = sum(
                    openings_current_cell[direction] ^ return_opening(get_type(adjacent_cell[direction]), get_rotation(adjacent_cell[direction]), (direction + 2) % 4 + 1) # a revoir
                    for direction in range(4)
                )

                # opening_bottom_face_top_cell = return_opening(get_t(top_cell), get_r(top_cell), 3)
                # opening_left_face_right_cell = return_opening(get_t(right_cell), get_r(right_cell), 4)
                # opening_top_face_bottom_cell = return_opening(get_t(bottom_cell), get_r(bottom_cell), 1)
                # opening_right_face_left_cell = return_opening(get_t(left_cell), get_r(left_cell), 2)


                # incompatible_openings = (opening_top_face_current_cell ^ opening_bottom_face_top_cell) + (
                #         opening_right_face_current_cell ^ opening_left_face_right_cell) + (
                #                         opening_bottom_face_current_cell ^ opening_top_face_bottom_cell) + (
                #                         opening_left_face_current_cell ^ opening_right_face_left_cell)


                updated_grid[i][j] = (piece, rotation, openings)

    return updated_grid

def show_grid(grid: Grid) -> None:
    """Affiche la grille de manière lisible."""
    for row in grid:
        print(" | ".join(f"{str(cell):<10}" for cell in row))
        print("-" * (len(row) * 13 - 3))
    print("\n")

def generate_grid() -> list[list[tuple]]:
    """
    :return: a grid that contains a solution but not found
    """

    ##### GRILLES PROBLEME NON RESOLU (gauche sujet) #####

    # return [
    #     [(5,1,1),(3,4,1),(4,1,0),(6,3,1),(3,4,1)],
    #     [(4,3,0),(1,1,3),(6,1,0),(6,1,1),(5,1,2)],
    #     [(4,1,1),(6,3,1),(6,3,1),(3,2,0),(5,2,1)],
    #     [(3,2,1),(1,1,2),(5,1,1),(6,4,1),(6,4,2)],
    #     [(2,1,0),(4,1,1),(2,1,0),(4,3,0),(3,4,1)],
    # ]

    ##### GRILLE SOLUTION SUJET (droite sujet) #####

    return [
        [(5, 2, 0), (3, 3, 0), (4, 4, 0), (6, 3, 0), (3, 3, 0)],
        [(4, 4, 0), (1, 1, 0), (6, 3, 0), (6, 4, 0), (5, 1, 0)],
        [(4, 1, 0), (6, 2, 0), (6, 1, 0), (3, 4, 0), (5, 1, 0)],
        [(3, 1, 0), (1, 1, 0), (5, 2, 0), (6, 3, 0), (6, 4, 0)],
        [(2, 1, 0), (4, 3, 0), (2, 1, 0), (4, 3, 0), (3, 1, 0)],
    ]



if __name__ == "__main__":
    random.seed(19)
    # initial_grid = [
    #     [(5, 2, 0), (3, 3, 0), (2, 1, 0)],
    #     [(4, 4, 0), (6, 4, 0), (2, 1, 0)],
    #     [(2, 1, 0), (3, 1, 0), (5, 2, 0)]
    # ]
    initial_grid = generate_grid()
    grid = randomize_grid(initial_grid)
    grid = create_padding(grid)
    grid = update_openings(grid)
    show_grid(grid)
