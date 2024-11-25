import math
from util import PIECE_OPENINGS, Grid, GridWraper, Cell, get_openings, get_rotation, get_size, get_type, return_opening, get_grid, get_grid_indice
from generate import _create_padding,_delete_padding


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

def is_terminal_state(wrap_grid: GridWraper) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    grid = get_grid(wrap_grid)
    return all(cell[2] == 0 for row in grid for cell in row) #Vérifie si toutes les cellules de la grille ont 0 ouvertures

######### TESTS BEN find_indices et successors_of_all ##########

# def _find_indices(grid, index):
#     """
#     Trouve les indices (ligne, colonne) correspondant à un index unique dans une grille.
#     """
#     nb_l, nb_c = get_size(grid)
#     row = index // nb_c
#     col = index % nb_c
#     if 0 <= row < nb_l and 0 <= col < nb_c:
#         return row, col
#     raise ValueError(f"Index {index} donne des indices en dehors de la matrice.")
#
#
# def successors_of_all(grid):
#     """
#     Génère les prochaines grilles à visiter en modifiant chaque cellule de la grille.
#     """
#     nb_l, nb_c = get_size(grid)
#     successors = []
#
#     for index in range(nb_l * nb_c):  # Parcours de chaque cellule via un index unique
#         i, j = _find_indices(grid, index)
#         c = grid[i][j]
#         current_type = get_type(c)
#         current_opening = get_openings(c)
#         current_rotation = get_rotation(c)  # La rotation actuelle de la pièce (c[1])
#
#         # Crée un set avec toutes les rotations, sauf celle qui est actuellement utilisée
#         new_rotations = {0, 1, 2, 3} - {current_rotation}
#
#         for r in new_rotations:  # Génère une nouvelle grille pour chaque rotation possible
#             new_grid = [row.copy() for row in grid]  # Crée une copie profonde de la grille
#             new_grid[i][j] = (current_type, r, current_opening)
#             successors.append(_delete_padding(update_openings(_create_padding(new_grid))))
#
#     return successors


def _find_indices(grid: Grid, p):
    nb_l, nb_c = get_size(grid)
    row = p // nb_c
    col = p % nb_c
    if 0 <= row < nb_l and 0 <= col < nb_c:
        return (row, col)
    raise ValueError(f"p: {p} donne des indices en dehors de la matrice. Il n'y a plus de successeurs")

def successors_of(wrap_grid: GridWraper) -> list[GridWraper]:
    """
    Donne les prochaines grilles à visiter
    p: profondeur actuel dans l'arbre
    """
    grid = get_grid(wrap_grid)

    new_rotations = set([0, 1, 2, 3])
    successors = []
    try :
        i, j = _find_indices(grid, get_grid_indice(wrap_grid))
        c: Cell = grid[i][j]
        current_type = get_type(c)
        current_opening = get_openings(c)
        # successors.append(c)
        for r in new_rotations:
            new_grid = [row.copy() for row in grid]
            new_grid[i][j] = (current_type, r, current_opening)
            update_openings_newgrid = _delete_padding(update_openings(_create_padding(new_grid)))
            successors.append((get_grid_indice(wrap_grid)+1,update_openings_newgrid))
        return successors
    except :
        return []

######### TESTS FLO successors_of ##########

# Transition  = Tuple[Description, State, Cost]
# def successors_of(grid: Grid, p: int) -> list[Grid]:
#     """
#     Donne les prochaines grilles à visiter
#     p: profondeur actuel dans l'arbre
#     """
#     s = set([0, 1, 2, 3])
#     successors = []
#     i, j = _find_indices(grid, p)
#     c: Cell = grid[i][j]
#     current_r = get_rotation(c)
#     current_type = get_type(c)
#     current_opening = get_openings(c)
#     # successors.append(c)
#     new_rotations = s.difference([current_r])
#     for r in new_rotations:
#         new_grid = [row.copy() for row in grid]
#         new_grid[i][j] = (current_type, r, current_opening)
#         successors.append(new_grid)
#     return successors


def transformations(grid):
    successors = successors_of(grid)
    res = []
    i=1
    for state in successors:
        res.append((f"action{i}",state,1))
        i += 1
    return res

# def transformations(grid):
#     # transition1 = ("n'exerce pas de rotation",[[(5, 1, 1), (3, 0, 3)], [(4, 3, 0), (6, 2, 1)]],1)
#     transition2 = ("exerce une rotation de 90°",[[(5, 0, 3), (3, 0, 2)], [(4, 3, 1), (6, 2, 1)]],1)
#     transition3 = ("exerce une rotation de 180°",[[(5, 2, 3), (3, 0, 2)], [(4, 3, 1), (6, 2, 1)]],1)
#     transition4 = ("exerce une rotation de 270°",[[(5, 3, 1), (3, 0, 3)], [(4, 3, 0), (6, 2, 1)]],1)
#
#     # # transition5 = ("n'exerce pas de rotation", [[(5, 1, 1), (3, 0, 3)], [(4, 3, 0), (6, 2, 1)]], 1)
#     transition6 = ("exerce une rotation de 90°", [[(5, 1, 1), (3, 1, 3)], [(4, 3, 0), (6, 2, 2)]], 1)
#     transition7 = ("exerce une rotation de 180°", [[(5, 1, 0), (3, 2, 1)], [(4, 3, 0), (6, 2, 2)]], 1)
#     transition8 = ("exerce une rotation de 270°", [[(5, 1, 0), (3, 3, 1)], [(4, 3, 0), (6, 2, 1)]], 1)
#     #
#     # # transition9 = ("n'exerce pas de rotation", [[(5, 1, 1), (3, 0, 3)], [(4, 3, 0), (6, 2, 1)]], 1)
#     transition10 = ("exerce une rotation de 90°", [[(5, 1, 1), (3, 0, 3)], [(4, 1, 2), (6, 2, 2)]], 1)
#     transition11 = ("exerce une rotation de 180°", [[(5, 1, 2), (3, 0, 3)], [(4, 2, 2), (6, 2, 2)]], 1)
#     transition12 = ("exerce une rotation de 270°", [[(5, 1, 1), (3, 0, 3)], [(4, 0, 2), (6, 2, 2)]], 1)
#     #
#     # # transition13 = ("n'exerce pas de rotation", [[(5, 1, 1), (3, 0, 3)], [(4, 3, 0), (6, 2, 1)]], 1)
#     transition14 = ("exerce une rotation de 90°", [[(5, 1, 1), (3, 0, 4)], [(4, 3, 1), (6, 1, 3)]], 1)
#     transition15 = ("exerce une rotation de 180°", [[(5, 1, 1), (3, 0, 4)], [(4, 3, 0), (6, 3, 3)]], 1)
#     transition16 = ("exerce une rotation de 270°", [[(5, 1, 1), (3, 0, 4)], [(4, 3, 0), (6, 0, 1)]], 1)
#
#     transition17 = ("exerce une rotation de 270°", [[(5, 1, 0), (3, 0, 0)],[(4, 3, 0), (6, 2, 0)]], 1)
#
#
#     state = [[(5, 0, 3), (3, 0, 3)], [(4, 1, 3), (6, 3, 4)]]
#     return [transition2,transition3,transition4,transition6,transition7,transition8,transition10,transition11,transition12,transition14,transition15,transition16,transition17]
#     # return [transition2,transition3,transition4]
#
#     # return (grid,successors_of(grid,0))