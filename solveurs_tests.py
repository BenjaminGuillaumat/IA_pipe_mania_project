
#### SOLVEUR TEST 1 ###

# def our_solver(wrap_state : StateWrapper):
#     state = get_state(wrap_state)
#     positions_to_process = create_positions_to_process(state)
#     rotations = {0, 1, 2, 3}
#     nb_l, nb_col = get_size(state)
#     while not _is_terminal_state(state):
#         for i in range(nb_l):
#             for j in range(nb_col):
#                 if (i,j) in positions_to_process:
#                     cell = state[i][j]
#                     type2 = get_type(cell)
#                     opening = get_openings(cell)
#                     rotation = get_rotation(cell)
#
#                     # Mettre l'entrée et la sortie à jour
#
#                     if (i, j) == (0, 0):
#                         good_rotation = return_good_position(type2, COIN_HAUT_GAUCHE)
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == nb_l - 1 and j == nb_col - 1:
#                         good_rotation = return_good_position(type2, COIN_BAS_DROITE)
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == 0 and j == nb_col - 1:
#                         good_rotation = return_good_position(type2, COIN_HAUT_DROITE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif i == nb_l - 1 and j == 0:
#                         good_rotation = return_good_position(type2, COIN_BAS_GAUCHE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif i == 0 and j != 0 and j != nb_col - 1:
#                         good_rotation = return_good_position(type2, HAUT)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif j == nb_col - 1 and i != 0 and i != nb_l - 1 :
#                         good_rotation = return_good_position(type2, DROITE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif i == nb_l - 1 and j != 0 and j != nb_col - 1 :
#                         good_rotation = return_good_position(type2, BAS)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif j == 0 and i != 0 and i != nb_l - 1 :
#                         good_rotation = return_good_position(type2, GAUCHE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     min = (opening, rotation)
#                     for r in (rotations - {rotation}):
#                         state[i][j] = (type2, r, opening)
#                         state = _update_openings(state, i, j)
#                         new_opening = get_openings(state[i][j])
#                         if new_opening <= min[0]:
#                             min = (new_opening, r)
#
#                     #     positions_to_process.remove((i,j))
#
#                     state[i][j] = (get_type(cell), min[1], min[0])
#                     state = _update_openings(state, i, j)
#             # draw(state)
#     return state


#### SOLVEUR TEST 2 ###


# def our_solver(wrap_state : StateWrapper):
#     state = get_state(wrap_state)
#     positions_to_process = create_positions_to_process(state)
#     rotations = {0, 1, 2, 3}
#     nb_l, nb_col = get_size(state)
#     while not _is_terminal_state(state):
#         for i in range(nb_l):
#             for j in range(nb_col):
#                 if (i,j) in positions_to_process:
#                     cell = state[i][j]
#                     type2 = get_type(cell)
#                     opening = get_openings(cell)
#                     rotation = get_rotation(cell)
#
#                     # Mettre l'entrée et la sortie à jour
#
#                     if (i, j) == (0, 0):
#                         good_rotation = return_good_position(type2, COIN_HAUT_GAUCHE)
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == nb_l - 1 and j == nb_col - 1:
#                         good_rotation = return_good_position(type2, COIN_BAS_DROITE)
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == 0 and j == nb_col - 1:
#                         good_rotation = return_good_position(type2, COIN_HAUT_DROITE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif i == nb_l - 1 and j == 0:
#                         good_rotation = return_good_position(type2, COIN_BAS_GAUCHE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         continue
#
#                     elif i == 0 and j != 0 and j != nb_col - 1:
#                         good_rotation = return_good_position(type2, HAUT)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     elif j == nb_col - 1 and i != 0 and i != nb_l - 1 :
#                         good_rotation = return_good_position(type2, DROITE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i,j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     elif i == nb_l - 1 and j != 0 and j != nb_col - 1 :
#                         good_rotation = return_good_position(type2, BAS)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     elif j == 0 and i != 0 and i != nb_l - 1 :
#                         good_rotation = return_good_position(type2, GAUCHE)
#                         if len(good_rotation) == 1 :
#                             positions_to_process.remove((i, j))
#                         state[i][j] = (type2, good_rotation[random.randint(0, len(good_rotation) - 1)], 0)
#                         state = _update_openings(state, i, j)
#                         if get_openings(state[i][j]) == 0 and (i, j) in positions_to_process:
#                             positions_to_process.remove((i, j))
#                         continue
#
#                     min = (opening, rotation)
#                     for r in (rotations - {rotation}):
#                         state[i][j] = (type2, r, opening)
#                         state = _update_openings(state, i, j)
#                         new_opening = get_openings(state[i][j])
#                         if new_opening <= min[0]:
#                             min = (new_opening, r)
#
#                     #     positions_to_process.remove((i,j))
#
#                     state[i][j] = (get_type(cell), min[1], min[0])
#                     state = _update_openings(state, i, j)
#             # draw(state)
#     return state


#### SOLVER DE BASE FONCTIONNEL


# def our_solver(wrap_state : StateWrapper):
#     state = get_state(wrap_state)
#     positions_to_process = create_positions_to_process(state)
#     rotations = {0, 1, 2, 3}
#     nb_l, nb_col = get_size(state)
#     while not _is_terminal_state(state):
#         for i in range(nb_l):
#             for j in range(nb_col):
#                 if (i,j) in positions_to_process:
#                     cell = state[i][j]
#                     type2 = get_type(cell)
#                     opening = get_openings(cell)
#                     rotation = get_rotation(cell)
#
#                     min = (opening, rotation)
#                     for r in (rotations - {rotation}):
#                         type1 = get_type(cell)
#                         state[i][j] = (type1, r, opening)
#                         state = _update_openings(state, i, j)
#                         new_opening = get_openings(state[i][j])
#                         if new_opening <= min[0]:
#                             min = (new_opening, r)
#
#                     #     positions_to_process.remove((i,j))
#
#                     state[i][j] = (get_type(cell), min[1], min[0])
#                     state = _update_openings(state, i, j)
#     return state