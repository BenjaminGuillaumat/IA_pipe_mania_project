from util import Grid, GridWrapper, Cell, get_openings, \
    get_size, \
    get_type, get_grid, get_grid_indice, _update_openings, get_rotation, _update_openings_whole_grid


def _is_terminal_state_wrap_grid(wrap_grid: GridWrapper) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in get_grid(wrap_grid) for cell in
               row)  # Vérifie si toutes les cellules de la grille ont 0 ouvertures

def _is_terminal_state(grid: Grid) -> bool:
    """ Vérifie si un état est terminal (problème résolu) ou non """
    return all(cell[2] == 0 for row in grid for cell in row)  # Vérifie si toutes les cellules de la grille ont 0 ouvertures


def _find_indices(grid: Grid, p):
    nb_l, nb_c = get_size(grid)
    row = p // nb_c
    col = p % nb_c
    if 0 <= row < nb_l and 0 <= col < nb_c:
        return (row, col)
    raise ValueError(
        f"p: {p} donne des indices en dehors de la matrice. Il n'y a plus de "
        f"successeurs")


def _successors_of(wrap_grid: GridWrapper) -> list[GridWrapper]:
    """ Donne les prochaines grilles à visiter avec moins d'appels à
    _update_openings. """
    grid = get_grid(wrap_grid)
    grid_indice = get_grid_indice(wrap_grid)

    try:
        i, j = _find_indices(grid, grid_indice)
        cell: Cell = grid[i][j]
        current_type = get_type(cell)
        current_opening = get_openings(cell)

        # Calculer une fois les bases de la cellule modifiée
        successors = []
        for r in range(4):  # Boucle directement sur les rotations
            # Construire une nouvelle cellule avec la rotation appliquée
            new_cell = (current_type, r, current_opening)

            # Construire une nouvelle grille en modifiant uniquement cette cellule
            new_grid = grid[:]  # Copie de référence des lignes
            new_grid[i] = grid[i][:]  # Copie la ligne concernée
            new_grid[i][j] = new_cell  # Remplace la cellule modifiée

            # Ajouter le successeur sans recalculer toutes les ouvertures
            successors.append((grid_indice + 1, new_grid))

        # Appeler _update_openings une seule fois après la génération des grilles
        updated_successors = [
            (state[0], _update_openings(state[1], i, j)) for state in
            successors
        ]

        return updated_successors

    except ValueError:  # Gérer les indices hors limite
        return []


def transformations(grid):
    """ Méthode transformations pour le solveur naif """
    successors = _successors_of(grid)
    transitions = []
    action_indice = 0
    for state in successors:
        transitions.append((f"action-{action_indice}", state, 1))
        action_indice += 1
    return transitions


def our_solver(wrap_grid : GridWrapper):
    grid = get_grid(wrap_grid)
    rotations = {0, 1, 2, 3}
    nb_l, nb_col = get_size(grid)
    while not _is_terminal_state(grid):
        for i in range(nb_l):
            for j in range(nb_col):
                cell = grid[i][j]
                opening = get_openings(cell)
                rotation = get_rotation(cell)
                min = (opening, rotation)
                for r in (rotations - {rotation}):
                    grid[i][j] = (get_type(cell), r, opening)
                    grid = _update_openings(grid, i, j)
                    new_opening = get_openings(grid[i][j])
                    if new_opening <= min[0]:
                        min = (new_opening, r)
                    else:
                        continue
                grid[i][j] = (get_type(cell), min[1], min[0])
                grid = _update_openings(grid, i, j)
    return grid