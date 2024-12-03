from typing import List, Tuple

# Dictionnaire des ouvertures des côtés des pièces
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

# Dictionnaire des rotations possibles de chaque pièces si elles sont placées sur les bordures de la grille de jeu
PIECE_ROTATION_POSSIBLE_EDGE = {
    2: [[0], [0], [0], [0], [0], [0], [0], [0]],
    3: [[1, 2], [2, 3], [0, 3], [0, 1], [2], [2], [0], [0]],
    4: [[0, 1, 3], [0, 1, 2], [1, 2, 3], [0, 2, 3], [1], [0, 1], [2, 3], [3]],
    5: [[1, 3], [0, 2], [1, 3], [0, 2], [1, 3], None, None, [1, 3]],
    6: [[2], [3], [0], [1], [2], None, None, [0]]
}

# Dictionnaire du nombre de rotations total de chaque pièces
NB_ROTATION_PIECE = {
    1: 1,
    2: 1,
    3: 4,
    4: 4,
    5: 2,
    6: 4
}

NB_PIECE = 6
NB_ROTATION = 4

# Direction
NB_DIRECTION = 4
HAUT = 0
DROITE = 1
BAS = 2
GAUCHE = 3
COIN_HAUT_GAUCHE = 4
COIN_HAUT_DROITE = 5
COIN_BAS_GAUCHE = 6
COIN_BAS_DROITE = 7

# Définitions de type pour une meilleure lisibilité

State = List[List[Tuple[int, int, int]]]
Grid = List[List]
StateWrapper = Tuple[int,State]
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


def get_size(state: State) -> tuple[int, int]:
    """ Retourne un tuple nb_lignes, nb_colonnes """
    return (len(state), len(state[0]))


def get_state(wrap_state: StateWrapper):
    return wrap_state[1]


def get_state_depth(wrap_state: StateWrapper):
    return wrap_state[0]


def get_neighbors(state, i, j) -> tuple[Cell, Cell, Cell, Cell]:
    """Récupération des voisins dans l'ordre ci-après: HAUT, DROITE, BAS, GAUCHE"""
    return state[i - 1][j], state[i][j + 1],  state[i + 1][j], state[i][j - 1]


def get_virtual_neighbor(state, i: int, j: int, direction: int, size) -> Cell:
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

    return state[ni][nj] #retourne la cellule normale si elle existe



