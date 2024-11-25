
import random
import time

from drawing import draw
from util import get_grid
from Solver_Naive import solver
from resolve import is_terminal_state,transformations, update_openings, successors_of
from generate import _randomize_grid,_create_padding,show_grid,generate_grid_randomly,_delete_padding

random.seed(18)

# initial_grid = [
#     [(5, 1, 0), (3, 2, 0), (2, 0, 0)],
#     [(4, 3, 0), (6, 3, 0), (2, 0, 0)],
#     [(2, 0, 0), (3, 0, 0), (5, 1, 0)]
# ]

initial_grid = [
    [(5, 1, 0), (3, 2, 0)],
    [(4, 3, 0), (6, 3, 0)]
]

# wrap_grid = (0,[[(5, 0, 1), (5, 1, 4)]])
wrap_grid = (0,[[(5, 0, 4), (5, 1, 1)]])


# draw(get_grid(wrap_grid))

# print(successors_of(wrap_grid))
# print(transformations(wrap_grid))
# print(is_terminal_state(wrap_grid))


# draw(grid)

# grid = generate_grid_randomly(10,10)
# draw(grid)


# print(_delete_padding(update_openings(_create_padding([[(5, 0, 1), (5, 1, 4)]]))))

# show_grid(_delete_padding(grid))


l = solver(transformations, is_terminal_state, wrap_grid)
print(l)
print(len(l))






# show_grid(grid)