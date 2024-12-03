import random
from drawing import draw
from Solver_Naive import solver
from resolve import solver_elagage_80, safe_adjacente_cell, return_opening_new, create_boolean_grid, \
    list_possible_rotation, \
    all_true_boolean_grid, solver_heuristique_openings_elagage, solver_heuristique_openings
from generate import generate_problem, wrap_initial_state, show_state
from util import get_state
import time

random.seed(125)
wrap_state = generate_problem(10, 10)
state = get_state(wrap_state)

show_state(state)
draw(state)
solution = solver_elagage_80(wrap_initial_state(state))
draw(solution)

### TEST 10*10 : seed(125)


# test = [[(6,1,4),(4,2,3)],[(3,2,2),(5,0,2)]]
#
# boolean_grid = create_boolean_grid(test)
#
# print(boolean_grid)
#
# list_safe_adjacente_cell = safe_adjacente_cell(0,0,boolean_grid,2,2)
#
# print(list_safe_adjacente_cell)
#
# print(return_opening_new(test,0,0,6,3,list_safe_adjacente_cell))
#
# possible_rotation = list_possible_rotation(test,0,0,6,list_safe_adjacente_cell)
#
# print(possible_rotation)

# for i in range(0, 10000):
#     random.seed(i)
#     print(i)
#     wrap_state = generate_problem(10, 10)
#     state = get_state(wrap_state)
#     solution = solver_heuristique_openings(wrap_initial_state(state))
#     # draw(solution)
# #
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


# import random
# import threading
#
# # Fonction pour exécuter `our_solver` dans un thread
# def solve_with_timeout(state, result):
#     try:
#         result["solution"] = our_solver(wrap_initial_state(state))
#     except Exception as e:
#         result["error"] = e
#
# # Ouvrir un fichier en mode écriture
# with open("successful_iterations.txt", "w") as file:
#     for i in range(10000):
#         random.seed(i)
#         print(f"Iteration: {i}")
#         wrap_state = generate_problem(51, 51)
#         state = get_state(wrap_state)
#
#         # Stocker les résultats dans un dictionnaire
#         result = {"solution": None, "error": None}
#
#         # Démarrer un thread pour exécuter `our_solver`
#         solver_thread = threading.Thread(target=solve_with_timeout, args=(state, result))
#         solver_thread.start()
#
#         # Attendre au maximum 2 secondes
#         solver_thread.join(2)
#
#         # Si le thread est toujours actif après 2 secondes, ignorer cette itération
#         if solver_thread.is_alive():
#             print(f"Iteration {i}: Timeout occurred, skipping to next.")
#             continue
#
#         # Vérifier si une erreur s'est produite dans `our_solver`
#         if result["error"]:
#             print(f"Iteration {i}: An error occurred: {result['error']}")
#             continue
#
#         # Si tout va bien, dessiner la solution et écrire dans le fichier
#         # draw(result["solution"])
#         file.write(f"{i}\n")  # Écrire l'itération réussie dans le fichier
#         file.flush()  # Forcer l'écriture dans le fichier immédiatement