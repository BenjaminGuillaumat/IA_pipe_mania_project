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

ROTATION_POSSIBLE = {
    2: [[0], [0], [0], [0], [0], [0], [0], [0]],
    3: [[1, 2], [2, 3], [0, 3], [0, 1], [2], [2], [0], [0]],
    4: [[0, 1, 3], [0, 1, 2], [1, 2, 3], [0, 2, 3], [1], [0, 1], [2, 3], [3]],
    5: [[1, 3], [0, 2], [1, 3], [0, 2], [1, 3], None, None, [1, 3]],
    6: [[2], [3], [0], [1], [2], None, None, [0]]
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

def get_state(wrap_state : StateWrapper) :
    return wrap_state[1]

def get_state_depth(wrap_state : StateWrapper):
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


def _update_openings_whole_state(state: State) -> State:
    """ Met à jour le nombre d'ouvertures de chaque cellule de la grille en considérant des bords implicites """

    updated_state = [row[:] for row in state]  # Copie de la grille
    size = get_size(state)

    for i in range(len(state)):
        for j in range(len(state[0])):
            cell = state[i][j]
            piece = get_type(cell)
            rotation = get_rotation(cell)

            openings_current_cell = [
                return_opening(piece, rotation, HAUT),  # Haut
                return_opening(piece, rotation, DROITE),  # Droite
                return_opening(piece, rotation, BAS),  # Bas
                return_opening(piece, rotation, GAUCHE)  # Gauche
            ]

            adjacent_cells = [
                get_virtual_neighbor(state, i, j, HAUT, size),
                get_virtual_neighbor(state, i, j, DROITE, size),
                get_virtual_neighbor(state, i, j, BAS, size),
                get_virtual_neighbor(state, i, j, GAUCHE, size)
            ]

            openings = sum(
                openings_current_cell[direction] ^ return_opening(
                    get_type(adjacent_cells[direction]),
                    get_rotation(adjacent_cells[direction]),
                    (direction + 2) % 4
                )
                for direction in range(NB_DIRECTION)
            )

            updated_state[i][j] = (piece, rotation, openings)

    return updated_state

def _update_openings(state: State, i, j) -> State:
    """ Met à jour le nombre d'ouvertures de chaque cellule de la grille en considérant des bords implicites """
    size = get_size(state)

    updated_state = [row[:] for row in state]  # Copie de la grille

    updated_state_size = get_size(updated_state)

    test = ((i,j),(i-1,j),(i,j+1),(i+1,j),(i,j-1))

    for (indice_ligne,indice_column) in test:

        if (0 <= indice_ligne < updated_state_size[0]) and (
                0 <= indice_column < updated_state_size[1]):

            cell = updated_state[indice_ligne][indice_column]
            piece = get_type(cell)
            rotation = get_rotation(cell)


            openings_current_cell = [
                return_opening(piece, rotation, 0),  # Haut
                return_opening(piece, rotation, 1),  # Droite
                return_opening(piece, rotation, 2),  # Bas
                return_opening(piece, rotation, 3)  # Gauche
            ]

            adjacent_cells = [
                get_virtual_neighbor(state, indice_ligne, indice_column, 0, size),
                get_virtual_neighbor(state, indice_ligne, indice_column, 1, size),
                get_virtual_neighbor(state, indice_ligne, indice_column, 2, size),
                get_virtual_neighbor(state, indice_ligne, indice_column, 3, size)
            ]

            openings = sum(
                openings_current_cell[direction] ^ return_opening(
                    get_type(adjacent_cells[direction]),
                    get_rotation(adjacent_cells[direction]),
                    (direction + 2) % 4
                )
                for direction in range(NB_DIRECTION)
            )

            updated_state[indice_ligne][indice_column] = (piece, rotation, openings)

    return updated_state
