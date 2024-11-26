import random
from drawing import draw
from Solver_Naive import solver
from resolve import transformations, _is_terminal_state, our_solver
from generate import generate_problem, wrap_initial_grid, show_grid
from util import get_grid
import time



random.seed(18) # se résout instant en 12x12
# random.seed(1) # boucle infiniment en 12x12

# initial_grid = [
#     [(5, 1, 0), (3, 2, 0), (2, 0, 0)],
#     [(4, 3, 0), (6, 3, 0), (2, 0, 0)],
#     [(2, 0, 0), (3, 0, 0), (5, 1, 0)]
# ]

# initial_grid = [[(5, 0, 3), (5, 0, 3)]]



# initial_grid = [
#     [(5, 0, 4), (3, 2, 1)],
#     [(2, 0, 2), (3, 3, 2)]
# ]
#
# draw(initial_grid)


wrap_grid = generate_problem(12,12)
grid = get_grid(wrap_grid)
draw(grid)

start = time.time()

solution = our_solver(wrap_initial_grid(grid))

end = time.time()
length = end - start

print("It took", length, "seconds!")


draw(solution)

# l = solver(transformations, _is_terminal_state, initial_grid)
# print(l)
# print(len(l))