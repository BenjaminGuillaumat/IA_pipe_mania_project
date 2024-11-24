
import random
import time

from drawing import draw
from Solver_Naive import solver
from resolve import is_terminal_state,transformations, successors_of, update_openings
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

grid = generate_grid_randomly(10,10)
draw(grid)


# grid = update_openings(_randomize_grid(_create_padding(initial_grid)))
# show_grid(grid)
# draw(grid)

# print(successors_of(grid,2))

# print(transformations(grid))
# print(is_terminal_state(grid))
# print(grid)

# print(solver(transformations,is_terminal_state,grid))






# show_grid(grid)