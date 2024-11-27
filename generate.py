import random
from util import BAS, DROITE, GAUCHE, HAUT, NB_DIRECTION, NB_PIECE, NB_ROTATION, State, \
    Cell, \
    get_openings, get_rotation, get_type, return_opening, StateWrapper, \
    get_virtual_neighbor, get_size, _update_openings_whole_state
from drawing import draw

def show_state(state: State) -> None:
    """ Affiche la grille dans le terminal """
    for row in state:
        print(row)
    print("\n")
    
def generate_state_manually() -> State:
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

def _generate_random_rotation(cell: Cell) -> Cell:
    """ Modifie la rotation d'une cellule aléatoirement """
    return (get_type(cell), random.randint(0, 3), get_openings(cell))

def _randomize_state(state: State) -> State:
    """ Applique une rotation aléatoire à toutes les cellules """
    return [[_generate_random_rotation(cell) for cell in row] for row in state]


def _generate_possible_cell(haut: Cell, droite: Cell, bas: Cell, gauche: Cell) -> Cell:
    """
    Renvoie une cellule possible (aléatoirement) en prenant en compte ces cellules adjacentes
    Si une des cellule adjacente n'est pas encore défini (None), alors il n'y a pas de contraintes d'ouverture ou de fermeture sur le côté concerné
    """
    adjacent_cells = [haut, droite, bas, gauche]

    while True:
        piece = random.randint(1, NB_PIECE)
        rotation = random.randint(0, NB_ROTATION - 1)

        openings_current_cell = [
            return_opening(piece, rotation, HAUT),
            return_opening(piece, rotation, DROITE),
            return_opening(piece, rotation, BAS), 
            return_opening(piece, rotation, GAUCHE)
        ]

        valid = True  # Cas d'arrêt. Quand ça reste à True après les 4 tours de boucle, alors on à notre pièce valide et on retourne la piece.

        for direction in range(NB_DIRECTION): # On regarde les ouverture sur les 4 faces de la cellule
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


def generate_state_solution(rows: int, columns: int) -> State:
    """ Retourne une grille résolu de taille rows * columns aléatoire """

    # ON créer un grille de taille rows*columns remplie de None (c'est à dire des cellules non encore remplies)
    state = [[None for _ in range(columns)] for _ in range(rows)]
    size = get_size(state)

    for i in range(0,rows):
        for j in range(0,columns):

            haut, droite, bas, gauche = [get_virtual_neighbor(state, i, j, direction,
                                                              size
                                                              ) for direction in range(NB_DIRECTION)]

            # Pour chaque cellule non remplie, on la remplie avec une pièce aléatoire mais qui vérifie les conditions de fermeture en fonction de ces cellules adjacentes
            state[i][j] = _generate_possible_cell(haut,droite,bas,gauche)

    return state

def wrap_initial_state(state: State) -> StateWrapper:
    return (0, state)

def generate_problem(rows: int, columns: int) -> StateWrapper:
    state = generate_state_solution(rows, columns)
    state = _randomize_state(state)
    state = _update_openings_whole_state(state)
    # draw(grid)
    state = wrap_initial_state(state)
    return state