
import random
import time

from drawing import draw
from generate import generate_grid_randomly

random.seed(19)

initial_grid = [
    [(5, 1, 0), (3, 2, 0), (2, 0, 0)],
    [(4, 3, 0), (6, 3, 0), (2, 0, 0)],
    [(2, 0, 0), (3, 0, 0), (5, 1, 0)]
]

# print(is_terminal_state(initial_grid))

start = time.time()

grid = generate_grid_randomly(10, 10)
# grid = randomize_grid(grid)

print(time.time() - start)

# show_grid(grid)
draw(grid)
#
# print(is_terminal_state(grid))
#
# grid = randomize_grid(grid)
# show_grid(grid)
# # draw(grid)
#
# print(is_terminal_state(grid))
#
# grid = update_openings(grid)
# show_grid(grid)
#
# print(is_terminal_state(grid))


# show_grid(grid)