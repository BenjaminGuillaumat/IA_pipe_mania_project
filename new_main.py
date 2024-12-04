import argparse
import random
import time

from drawing import draw
from generate import generate_problem, wrap_initial_state, show_state
from resolve import transformations, _is_terminal_state_wrap
from solvers import backtracking_solver, heuristic_openings_with_pruning_solver, heuristic_openings_solver
from solvers import pruning_solver_80_percent
from util import get_state


def main():
    parser = argparse.ArgumentParser(description="Générer un jeu et résoudre avec le solveur choisi.")
    parser.add_argument(
        "-s", "--solver",
        type=str,
        choices=[
            "backtracking_solver",
            "heuristic_openings_with_pruning_solver",
            "heuristic_openings_solver",
            "pruning_solver_80_percent"
        ],
        default="pruning_solver_80_percent",
        help="Le solveur à utiliser. Options : 'backtracking_solver', "
             "'heuristic_openings_with_pruning_solver', 'heuristic_openings_solver', 'pruning_solver_80_percent'."
    )
    parser.add_argument(
        "-r", "--rows",
        type=int,
        default=10,
        help="Nombre de lignes du problème (par défaut : 30)"
    )
    parser.add_argument(
        "-c", "--cols",
        type=int,
        default=10,
        help="Nombre de colonnes du problème (par défaut : 30)"
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=125,
        help="Seed pour le générateur aléatoire (par défaut : 125)"
    )

    args = parser.parse_args()

    random.seed(args.seed)

    # Génération du problème
    wrap_state = generate_problem(args.rows, args.cols)
    state = get_state(wrap_state)

    # Affichage de l'état initial
    print("État initial du problème généré :")
    show_state(state)
    draw(state)

    print(f"Résolution avec le solveur : {args.solver}")
    solveurs = {
        "backtracking_solver": lambda ws: backtracking_solver(transformations, _is_terminal_state_wrap, ws),
        "pruning_solver_80_percent": pruning_solver_80_percent,
        "heuristic_openings_with_pruning_solver": heuristic_openings_with_pruning_solver,
        "heuristic_openings_solver": heuristic_openings_solver,
    }

    solver_function = solveurs.get(args.solver)
    if not solver_function:
        raise ValueError(f"Le solveur spécifié ({args.solver}) n'est pas valide.")

    start = time.time()

    solution = solver_function(wrap_initial_state(state))

    end = time.time()
    length = end - start

    print("Temps d'exécution du solveur : ", length, "secondes")


    # Affichage de la solution
    print(f"Solution trouvée : {solution}, {len(solution)}")
    draw(solution)


if __name__ == "__main__":
    main()
