import random
from typing import List, Tuple
import tkinter as tk
from PIL import Image, ImageTk

#########################################################
############### DEFINITIONS DES VARIABLES ###############
#########################################################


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

###########################################################
################## INTERFACE GRAPHIQUE ####################
###########################################################

CELL_SIZE = 100

PIECE_IMAGES = {}

def load_images():
    """ Charge les images des pièces et leurs rotations possibles """
    for i in range(0, 9):
        image = Image.open(f"assets\\piece_{i}.png").resize((CELL_SIZE, CELL_SIZE), Image.Resampling.LANCZOS)

        PIECE_IMAGES[i] = {
            0: ImageTk.PhotoImage(image),  # rotation de 0° (image de base)
            1: ImageTk.PhotoImage(image.rotate(-90, expand=True)),  # rotation de 90°
            2: ImageTk.PhotoImage(image.rotate(-180, expand=True)),  # rotation de 180°
            3: ImageTk.PhotoImage(image.rotate(-270, expand=True))  # rotation de 270°
        }

def draw_grid(canvas, grid: Grid):
    """ Dessine la grille de jeu sur le canevas """
    canvas.delete("all")  # Efface l'ancien contenu
    rows, cols = len(grid), len(grid[0])

    for i in range(rows):
        for j in range(cols):
            x1, y1 = j * CELL_SIZE, i * CELL_SIZE

            cell = grid[i][j]
            piece = get_type(cell)
            rotation = get_rotation(cell)

            # On affiche la pièce avec sa rotation correspondante
            if piece in PIECE_IMAGES and rotation in PIECE_IMAGES[piece]:
                image = PIECE_IMAGES[piece][rotation]
                canvas.create_image(x1, y1, anchor=tk.NW, image=image)
            else:
                # On dessine un carré blanc si la pièce est inconnu
                canvas.create_rectangle(
                    x1, y1, x1 + CELL_SIZE, y1 + CELL_SIZE, fill="white", outline="black"
                )


def update_interface(grid: Grid, canvas):
    """ Met à jour l'interface graphique avec la grille actuelle """
    draw_grid(canvas, grid)


def draw(grid: Grid):
    """ Programme principal pour afficher l'interface graphique de notre problème"""
    root = tk.Tk()
    root.title("Graphical interface - the connection game - Florian Mauberger, Benjamin Guillaumat-Tailliet")

    load_images() # Charger les images

    rows, cols = len(grid), len(grid[0])
    canvas_width, canvas_height = cols * CELL_SIZE, rows * CELL_SIZE

    canvas = tk.Canvas(root, width=canvas_width, height=canvas_height) # On créer le caneva
    canvas.pack()

    update_interface(grid, canvas) # Afficher la grille initiale

    root.mainloop() # Lancer la boucle principale


#######################################################################
############### AFFICHAGE D'UNE GRILLE DANS LE TERMINAL ###############
#######################################################################

def show_grid(grid: Grid) -> None:
    """ Affiche la grille de manière plus 'lisible' dans le terminal """
    for row in grid:
        print(" | ".join(f"{str(cell):<10}" for cell in row))
        print("-" * (len(row) * 13 - 3))
    print("\n")


#######################################
############### GETTERS ###############
#######################################

def get_type(cell: Cell) -> int:
    """ Permet de récupérer le type d'une pièce """
    return cell[0]

def get_rotation(cell: Cell) -> int:
    """ Permet de récupérer la rotation d'une pièce """
    return cell[1]

def get_openings(cell: Cell) -> int:
    """ Permet de récupérer le nombre d'ouvertures d'une pièce """
    return cell[2]


#########################################
############### FONCTIONS ###############
#########################################

def return_opening(piece: int, rotation: int, direction: int) -> int:
    """ Retourne l'état d'ouverture (1 ou 0) pour une pièce donnée """
    return PIECE_OPENINGS[piece][rotation][direction]

def generate_random_rotation(cell: Cell) -> Cell:
    """ Modifie la rotation d'une cellule aléatoirement """
    return (get_type(cell), random.randint(0, 3), get_openings(cell))

def randomize_grid(grid: Grid) -> Grid:
    """ Applique une rotation aléatoire à toutes les cellules """
    return [[cell if get_type(cell) in (0,7,8) else generate_random_rotation(cell) for cell in row] for row in grid]

def create_padding(grid: Grid) -> Grid:
    """ Ajoute une bordure tout autour de la grille """
    width, height = len(grid[0]), len(grid)
    padded_grid = [[(0, 0, 0) for _ in range(width + 2)] for _ in range(height + 2)] # Création d'une grille de la taille de la grille principale + une bordure autour

    # Copier les cellules existantes dans la grille avec un décalage
    for i in range(height):
        for j in range(width):
            padded_grid[i + 1][j + 1] = grid[i][j]

    # Ajouter l'entrée et la sortie d'eau
    padded_grid[1][0] = (7, 0, 0)  # Entrée
    padded_grid[height][width + 1] = (8, 0, 0)  # Sortie

    return padded_grid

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

def generate_possible_cell(haut: Cell, droite: Cell, bas: Cell, gauche: Cell) -> Cell:
    """
    Renvoie une cellule possible (aléatoirement) en prenant en compte ces cellules adjacentes
    Si une des cellule adjacente n'est pas encore défini (None), alors il n'y a pas de contraintes d'ouverture ou de fermeture sur le côté concerné
    """
    adjacent_cells = [haut, droite, bas, gauche]

    while True:
        piece = random.randint(1, 6)
        rotation = random.randint(0, 3)

        openings_current_cell = [
            return_opening(piece, rotation, 0),  # Haut
            return_opening(piece, rotation, 1),  # Droite
            return_opening(piece, rotation, 2),  # Bas
            return_opening(piece, rotation, 3)   # Gauche
        ]

        valid = True  # Cas d'arrêt. Quand ça reste à True après les 4 tours de boucle, alors on à notre pièce valide et on retourne la piece.

        for direction in range(4): # On regarde les ouverture sur les 4 faces de la cellule
            adjacent_cell = adjacent_cells[direction]

            if adjacent_cell is None: # Si on à une cellule adjacente "None", alors on accepte 1 ou 0 (ouvert ou fermé) pour ce côté (ça n'a pas d'importance)
                continue

            # Si on à une cellule adjacente différente de None, alors on vérifie que le côté est bien fermé (=0)
            opening = openings_current_cell[direction] ^ return_opening(
                get_type(adjacent_cell),
                get_rotation(adjacent_cell),
                (direction + 2) % 4)

            if opening != 0: # Si le côté est ouvert (!=0) alors la pièce n'est pas bonne et on va essayer avec une autre pièce dans une autre position
                valid = False
                break

        if valid: # Si on a une pièce valide on la retourne
            return (piece, rotation, 0)

def is_terminal_state(grid: Grid) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in grid for cell in row) #Vérifie si toutes les cellules de la grille ont 0 ouvertures

##############################################################
############### GENERATION DE GRILLES RESOLUES ###############
##############################################################

def generate_grid_manually() -> Grid:
    """ Retourne une grille d'un problème écrit à la main """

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

def generate_grid_randomly(rows: int,columns: int) -> Grid:
    """ Retourne une grille résolu de taille rows * columns aléatoire """

    # ON créer un grille de taille rows*columns remplie de None (c'est à dire des cellules non encore remplies)
    random_grid_with_padding = create_padding([[None for _ in range(columns)] for _ in range(rows)])

    for i in range(1,rows+1):
        for j in range(1,columns+1):

            adjacent_cell = [
                random_grid_with_padding[i - 1][j],  # Haut
                random_grid_with_padding[i][j + 1],  # Droite
                random_grid_with_padding[i + 1][j],  # Bas
                random_grid_with_padding[i][j - 1]  # Gauche
            ]

            # Pour chaque cellule non remplie, on la remplie avec une pièce aléatoire mais qui vérifie les conditions de fermeture en fonction de ces cellules adjacentes
            random_grid_with_padding[i][j] = generate_possible_cell(adjacent_cell[0],adjacent_cell[1],adjacent_cell[2],adjacent_cell[3])

    return random_grid_with_padding


#####################################
############### TESTS ###############
#####################################


if __name__ == "__main__":
    random.seed(19)

    initial_grid = [
        [(5, 1, 0), (3, 2, 0), (2, 0, 0)],
        [(4, 3, 0), (6, 3, 0), (2, 0, 0)],
        [(2, 0, 0), (3, 0, 0), (5, 1, 0)]
    ]

    print(is_terminal_state(initial_grid))

    # initial_grid = generate_grid_manually()
    # grid = randomize_grid(initial_grid)
    # grid = create_padding(grid)
    # grid = update_openings(grid)
    # show_grid(grid)
    # draw(grid)


    grid = generate_grid_randomly(5,10)
    show_grid(grid)
    draw(grid)

    print(is_terminal_state(grid))

    grid = randomize_grid(grid)
    show_grid(grid)
    # draw(grid)

    print(is_terminal_state(grid))

    grid = update_openings(grid)
    show_grid(grid)

    print(is_terminal_state(grid))


    # show_grid(grid)




