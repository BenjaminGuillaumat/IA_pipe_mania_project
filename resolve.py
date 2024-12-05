import random

from util import State, Grid, StateWrapper, Cell, get_openings, \
    get_size, \
    get_type, get_state, get_state_depth, get_rotation, \
    PIECE_ROTATION_POSSIBLE_EDGE, COIN_HAUT_GAUCHE, HAUT, COIN_HAUT_DROITE, DROITE, COIN_BAS_DROITE, COIN_BAS_GAUCHE, BAS, GAUCHE, \
    NB_DIRECTION, return_opening, get_virtual_neighbor, NB_ROTATION_PIECE


def _is_terminal_state_wrap(wrap_state: StateWrapper) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in get_state(wrap_state) for cell in
               row)  # Vérifie si toutes les cellules de la grille ont 0 ouvertures


def _is_terminal_state(state: State) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in state for cell in row)  # Vérifie si toutes les cellules de la grille ont 0 ouvertures


def _find_indices(state: State, p: int):
    nb_l, nb_c = get_size(state)
    row = p // nb_c
    col = p % nb_c
    if 0 <= row < nb_l and 0 <= col < nb_c:
        return (row, col)
    raise ValueError(
        f"p: {p} donne des indices en dehors de la matrice. Il n'y a plus de "
        f"successeurs")


def _successors_of(wrap_state: StateWrapper) -> list[StateWrapper]:
    """ Donne les prochaines grilles à visiter avec moins d'appels à
    _update_openings. """
    state = get_state(wrap_state)
    state_depth = get_state_depth(wrap_state)

    try:
        i, j = _find_indices(state, state_depth)
        cell: Cell = state[i][j]
        current_type = get_type(cell)
        current_opening = get_openings(cell)

        # Calculer une fois les bases de la cellule modifiée
        successors = []
        for r in range(4):  # Boucle directement sur les rotations
            # Construire une nouvelle cellule avec la rotation appliquée
            new_cell = (current_type, r, current_opening)

            # Construire une nouvelle grille en modifiant uniquement cette cellule
            new_state = state[:]  # Copie de référence des lignes
            new_state[i] = state[i][:]  # Copie la ligne concernée
            new_state[i][j] = new_cell  # Remplace la cellule modifiée

            # Ajouter le successeur sans recalculer toutes les ouvertures
            successors.append((state_depth + 1, new_state))

        # Appeler _update_openings une seule fois après la génération des grilles
        updated_successors = [
            (state[0], _update_openings(state[1], i, j)) for state in
            successors
        ]

        return updated_successors

    except ValueError:  # Gérer les indices hors limite
        return []


def transformations(wrap_state: StateWrapper) -> list:
    """ Méthode transformations pour le solveur naif """
    successors = _successors_of(wrap_state)
    transitions = []
    action_indice = 0
    for wrap_state in successors:
        transitions.append((f"action-{action_indice}", wrap_state, 1))
        action_indice += 1
    return transitions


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





def create_positions_to_process(state: State) -> list:
    """ Retourne une liste contenant toutes les positions (tuple (i,j)) des cellules dans une grille de jeu donnée """
    positions_to_process = []
    nb_l, nb_col = get_size(state)
    for i in range(nb_l):
        for j in range(nb_col):
            positions_to_process.append((i,j))
    return positions_to_process


def possible_rotations_edge(piece_type: int, wall_position: int):
    """ Retourne les rotations possibles pour une pièce dans un coin ou sur un bord de la grille de jeu """
    return PIECE_ROTATION_POSSIBLE_EDGE[piece_type][wall_position]


def create_boolean_grid(state: State) -> Grid:
    """ Créer une grille de même taille que la grille de jeu contenant que des False"""
    nb_l, nb_col = get_size(state)
    boolean_grid = [[False for _ in range(nb_col)] for _ in range(nb_l)]
    return boolean_grid


def safe_adjacente_cell(i: int ,j: int, boolean_grid: Grid, nb_l: int, nb_col: int) -> list:
    """ Retourne une liste indiquant les directions (haut, droite, bas, gauche) des cellules adjacentes sécurisées """
    res = []
    cell_adjacente_direction = {0: boolean_grid[i - 1][j] if i != 0 else True,
            1: boolean_grid[i][j + 1] if j != nb_col-1 else True,
            2: boolean_grid[i + 1][j] if i != nb_l-1 else True,
            3: boolean_grid[i][j-1] if j != 0 else True
            }
    for i in range(NB_DIRECTION):
        if cell_adjacente_direction[i]:
            res.append(i)
    return res


def return_opening_according_secure_cells(nb_l: int, nb_col: int, state: State, i: int, j: int, piece_type: int, rotation: int, list_safe_adjacente_cell: list) -> int:
    """ Retourne le nombre d'ouverture d'une pièce selon les cellules adjacentes sécurisées """

    openings_current_cell = [
        return_opening(piece_type, rotation, HAUT),  # Haut
        return_opening(piece_type, rotation, DROITE),  # Droite
        return_opening(piece_type, rotation, BAS),  # Bas
        return_opening(piece_type, rotation, GAUCHE)  # Gauche
    ]

    adjacent_cells = [
        get_virtual_neighbor(state, i, j, HAUT, (nb_l,nb_col)),
        get_virtual_neighbor(state, i, j, DROITE, (nb_l,nb_col)),
        get_virtual_neighbor(state, i, j, BAS, (nb_l,nb_col)),
        get_virtual_neighbor(state, i, j, GAUCHE, (nb_l,nb_col))
    ]

    openings = sum(
        openings_current_cell[direction] ^ return_opening(
            get_type(adjacent_cells[direction]),
            get_rotation(adjacent_cells[direction]),
            (direction + 2) % 4
        )
        for direction in list_safe_adjacente_cell
    )

    return openings


def list_possible_rotation(nb_l: int, nb_col: int, state: State, i: int, j: int, piece_type: int, list_safe_adjacente_cell: list) -> list:
    """ Retourne un liste contenant les rotations possibles d'une pièce en fonction des cellules fixées adjacentes """
    openings = []
    for rotation in range(NB_ROTATION_PIECE[piece_type]):
        openings.append(return_opening_according_secure_cells(nb_l, nb_col, state, i, j, piece_type, rotation, list_safe_adjacente_cell))
    possible_rotation = []
    for i in range(NB_ROTATION_PIECE[piece_type]):
        if openings[i] == 0:
            possible_rotation.append(i)
    return possible_rotation


def all_true_boolean_grid(boolean_grid: Grid) -> bool:
    """ Retourne un boolean indiquant si la grille est remplie de True """
    return all(all(row) for row in boolean_grid)




