import random
from drawing import draw
from Solver_Naive import solver
from resolve import transformations, _is_terminal_state, our_solver, _is_terminal_state_wrap
from generate import generate_problem, wrap_initial_state, show_state
from util import get_state
import time


# for i in range(10000):
#     random.seed(i)
#     print(i)
#     wrap_state = generate_problem(2, 2)
#     state = get_state(wrap_state)
#     solution = our_solver(wrap_initial_state(state))
#     # draw(solution)

random.seed(493)
wrap_state = generate_problem(4, 4)
state = get_state(wrap_state)

show_state(state)
draw(state)
# solution = our_solver(wrap_initial_state(state))
l = solver(transformations, _is_terminal_state_wrap, wrap_state)
print(l)
draw(l[-1][-1][1][1])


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