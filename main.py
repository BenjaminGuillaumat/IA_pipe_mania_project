from drawing import draw
from Solver_Naive import solver
from resolve import transformations, _is_terminal_state
from generate import generate_problem

# random.seed(18)

# initial_grid = [
#     [(5, 1, 0), (3, 2, 0), (2, 0, 0)],
#     [(4, 3, 0), (6, 3, 0), (2, 0, 0)],
#     [(2, 0, 0), (3, 0, 0), (5, 1, 0)]
# ]

# initial_grid = [[(5, 0, 2), (5, 1, 1)]]

# initial_grid = [
#     [(5, 1, 0), (3, 2, 0)],
#     [(4, 3, 0), (6, 0, 0)]
# ]

initial_grid = generate_problem(2,2)

l = solver(transformations, _is_terminal_state, initial_grid)
print(l)
print(len(l))

draw(l[-1][-1][1][-1])