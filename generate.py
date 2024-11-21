import random
from operator import truediv
from typing import List, Tuple


# TODO : mettre un modulo pour les rotation de pièces (exe: la croix n'a qu'une rotation donc modulo 4)

def generate_grid() -> list[list[tuple]]:
    """
    1: +
    2: V
    3: L
    4: r: robinet
    5: I
    6: T
    :return: a grid that contains a solution but not found
    """

    ##### GRILLES PROBLEME NON RESOLU #####

    # return [
    #     [('I',1,1),('L',4,1),('r',1,0),('T',3,1),('L',4,1)],
    #     [('r',3,0),('+',1,3),('T',1,0),('T',1,1),('I',1,2)],
    #     [('r',1,1),('T',3,1),('T',3,1),('L',2,0),('I',2,1)],
    #     [('L',2,1),('+',1,2),('I',1,1),('T',4,1),('T',4,2)],
    #     [('V',1,0),('r',1,1),('V',1,0),('r',3,0),('L',4,1)],
    # ]

    # return [
    #     [(5,1,1),(3,4,1),(4,1,0),(6,3,1),(3,4,1)],
    #     [(4,3,0),(1,1,3),(6,1,0),(6,1,1),(5,1,2)],
    #     [(4,1,1),(6,3,1),(6,3,1),(3,2,0),(5,2,1)],
    #     [(3,2,1),(1,1,2),(5,1,1),(6,4,1),(6,4,2)],
    #     [(2,1,0),(4,1,1),(2,1,0),(4,3,0),(3,4,1)],
    # ]

    ##### GRILLES PROBLEME RESOLU #####

    # return [
    #     [('I', 2, 0), ('L', 3, 0), ('r', 4, 0), ('T', 3, 0), ('L', 3, 0)],
    #     [('r', 4, 0), ('+', 1, 0), ('T', 3, 0), ('T', 4, 0), ('I', 1, 0)],
    #     [('r', 1, 0), ('T', 2, 0), ('T', 1, 0), ('L', 4, 0), ('I', 1, 0)],
    #     [('L', 1, 0), ('+', 1, 0), ('I', 2, 0), ('T', 3, 0), ('T', 4, 0)],
    #     [('V', 1, 0), ('r', 3, 0), ('V', 1, 0), ('r', 3, 0), ('L', 1, 0)],
    # ]

    # return [
    #     [(5, 2, 0), (3, 0, 0), (4, 4, 0), (6, 3, 0), (3, 3, 0)],
    #     [(4, 4, 0), (1, 1, 0), (6, 3, 0), (6, 4, 0), (5, 1, 0)],
    #     [(4, 1, 0), (6, 2, 0), (6, 1, 0), (3, 4, 0), (5, 1, 0)],
    #     [(3, 1, 0), (1, 1, 0), (5, 2, 0), (6, 3, 0), (6, 4, 0)],
    #     [(2, 1, 0), (4, 3, 0), (2, 1, 0), (4, 3, 0), (3, 1, 0)],
    # ]

    ##### GRILLE OUVERTURES FAUSSE POUR TESTS #####

    return [
        [(5, 2, 0), (3, 0, 0), (4, 4, 0), (6, 3, 0), (3, 3, 0)],
        [(4, 4, 0), (1, 1, 0), (6, 3, 0), (6, 4, 0), (5, 1, 0)],
        [(4, 1, 0), (6, 2, 0), (6, 1, 0), (3, 4, 0), (5, 1, 0)],
        [(3, 1, 0), (1, 1, 0), (5, 2, 0), (6, 3, 0), (6, 4, 0)],
        [(2, 1, 0), (4, 3, 0), (2, 1, 0), (4, 3, 0), (3, 1, 0)],
    ]


def show_grid(grid):
    for ligne in grid:
        print(" | ".join(f"{str(tuple_):<10}" for tuple_ in ligne))
        print("-" * (len(ligne) * 13 - 3))
    print("\n")


# Indice de 0 à 3 : position de la pièce. 4 éléments dans les sous-listes : haut,droite,bas,gauche
# un 1 correspond à une ouverture, un 0 une fermeture
# Ces listes correspondent aux case adjacentes à vérifier selon la rotation actuelle de la cellule

dict_pieces_openings = {
    0: [[0,0,0,0]], #padding
    1: [[1, 1, 1, 1],[1, 1, 1, 1],[1, 1, 1, 1],[1, 1, 1, 1]], #piece 1
    2: [[0, 0, 0, 0],[0, 0, 0, 0],[0, 0, 0, 0],[0, 0, 0, 0]], #piece 2
    3: [[1, 1, 0, 0], [0, 1, 1, 0], [0, 0, 1, 1], [1, 0, 0, 1]], #piece 3
    4: [[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]], #piece 4
    5: [[1, 0, 1, 0], [0, 1, 0, 1],[1, 0, 1, 0], [0, 1, 0, 1]], #piece 5
    6: [[1, 1, 0, 1], [1, 1, 1, 0], [0, 1, 1, 1], [1, 0, 1, 1]], #piece 6
    7: [[0,1,0,0]], #enter
    8: [[0,0,0,1]] #exit
}

def get_t(cell):
    """Get type of the cell"""
    return cell[0]

def get_r(cell):
    """Get the rotation of the cell"""
    return cell[1]

def get_z(cell):
    """Get the numbers of openings around the cell"""
    return cell[2]


def return_opening(piece, rotation, direction_voulu):
    """

    :param piece: Premier élément d'une cellule (exe "T" dans ("T",2,4))
    :param rotation: Deuxième élément d'une cellule (exe 2 dans ("T",2,4))
    :param direction_voulu: 1 pour haut, 2 pour droite, 3 pour bas, 4 pour gauche
    :return: 1 si ouvert, 0 si fermé
    """
    return dict_pieces_openings[piece][rotation - 1][direction_voulu - 1]


def update_openings(grid):
    """
    Update the z component of a cell: z :: int (number of openings)
    """
    newgrid = grid.copy()
    for i in range(len(grid)):  # Itération sur les indices des lignes
        for j in range(len(grid[i])):  # Itération sur les indices des colonnes
            current_cell = grid[i][j]
            current_cell_t = get_t(current_cell)
            current_cell_r = get_r(current_cell)
            if current_cell_t != 0 and current_cell_t != 7 and current_cell_t != 8:

                top_cell = grid[i - 1][j]  # vérifier bool du bas
                right_cell = grid[i][j + 1]  # vérifier bool de gauche
                bottom_cell = grid[i + 1][j]  # vérifier bool du haut
                left_cell = grid[i][j - 1]  # vérifier bool du droite

                # Ouverture   _    de quelle face    _    de quelle cellule
                opening_top_face_current_cell = return_opening(current_cell_t, current_cell_r, 1)
                opening_right_face_current_cell = return_opening(current_cell_t, current_cell_r, 2)
                opening_bottom_face_current_cell = return_opening(current_cell_t, current_cell_r, 3)
                opening_left_face_current_cell = return_opening(current_cell_t, current_cell_r, 4)

                opening_bottom_face_top_cell = return_opening(get_t(top_cell), get_r(top_cell), 3)
                opening_left_face_right_cell = return_opening(get_t(right_cell), get_r(right_cell), 4)
                opening_top_face_bottom_cell = return_opening(get_t(bottom_cell), get_r(bottom_cell), 1)
                opening_right_face_left_cell = return_opening(get_t(left_cell), get_r(left_cell), 2)

                nb_openings = (opening_top_face_current_cell ^ opening_bottom_face_top_cell) + (
                            opening_right_face_current_cell ^ opening_left_face_right_cell) + (
                                           opening_bottom_face_current_cell ^ opening_top_face_bottom_cell) + (
                                           opening_left_face_current_cell ^ opening_right_face_left_cell)

                newgrid[i][j] = (get_t(current_cell), get_r(current_cell), nb_openings)

    return newgrid




def find_number_opening_cell(cell):
    ...


def change_rotation(cell):
    return (get_t(cell), random.randint(1, 4), get_z(cell))


def randomised_grid(grid):
    return [[change_rotation(cell) if cell[0] != 0 else cell for cell in l] for l in grid]


def is_close(cell):
    return get_z(cell) == 0


def is_terminal_state(state):
    return all(all(o == 0 for (a, _, o) in l) for l in state)


def create_tree_from_grid(grid: list[list[tuple]]):
    """
    Create a searchable tree in order to find a solution from an initial grid
    :param grid: a grid that contains a solution but not found:
    """
    ...


def solve_from_tree() -> list[tuple[tuple[int, int], int]]:
    """
    :return: a list with all required operation to solve the problem
    [((x,y),r) for e in E]
    """
    ...

def create_padding(grid) -> list[list]:
    w, h = len(grid[0]), len(grid)
    new_grid = [[(0,0,0) for _ in range(w + 2)] for _ in range(h + 2)]

    for i in range(0, len(grid)):
        for j in range(0, len(grid[0])):
            new_grid[1][0] = (7,0,0)
            new_grid[len(grid)][len(grid[0])+1] = (8, 0, 0)
            new_grid[i+1][j+1] = grid[i][j]

    return new_grid

if __name__ == "__main__":
    random.seed(19)
    g = [
        [(5,2,0), (3,3,0), (2,1,0)],
        [(4,4,0), (6,4,0), (2,1,0)],
        [(2,1,0), (3,1,0), (5,2,0)]
    ]
    # g = generate_grid()
    g = randomised_grid(g)
    
    g = create_padding(g)

    g = update_openings(g)
    show_grid(g)
