import random
from drawing import draw
from Solver_Naive import solver
from resolve import transformations, _is_terminal_state, our_solver, _is_terminal_state_wrap, \
    create_positions_to_process
from generate import generate_problem, wrap_initial_state, show_state
from util import get_state
import time

# random.seed(1)
# wrap_state = generate_problem(5, 5)
# state = get_state(wrap_state)
#
# show_state(state)
# draw(state)
# solution = our_solver(wrap_initial_state(state))
# draw(solution)

for i in range(0,10000):
    random.seed(i)
    print(i)
    wrap_state = generate_problem(3, 3)
    state = get_state(wrap_state)
    solution = our_solver(wrap_initial_state(state))
    # draw(solution)

# l = solver(transformations, _is_terminal_state_wrap, wrap_state)
# print(l)
# draw(l[-1][-1][1][1])


# start = time.time()
#
#
#
# end = time.time()
# length = end - start
#
# print("It took", length, "seconds!")


# l = solver(transformations, _is_terminal_state, initial_state)
# print(l)
# print(len(l))