# Projet IA - implementation

# Installation
```
sudo apt-get install python3-tk python3-pil python3-pil.imagetk
```

# A revoir

# Résumé des solveurs

- **`backtracking_solver`** : Utilise une méthode de backtracking simple pour explorer toutes les transitions possibles sans heuristique ni optimisation spécifique.

- **`pruning_solver_80_percent`** : Applique un élagage rapide pour fixer environ 80 % des pièces de la grille à l'aide d'heuristiques, laissant les 20 % restants pour une recherche plus approfondie.

- **`heuristic_openings_with_pruning_solver`** : Combine une heuristique basée sur le nombre d'ouvertures des pièces avec un élagage qui fixe les pièces triviales, réduisant ainsi l'espace de recherche.

- **`heuristic_openings_solver`** : Se concentre sur la minimisation des ouvertures pour chaque pièce en utilisant une heuristique, sans élagage supplémentaire.

- **`edge_aware_heuristic_solver`** : Gère spécifiquement les pièces sur les bords et les coins, en les retirant de la liste des positions à traiter après leur rotation, ce qui optimise les performances.

- **`edge_completion_heuristic_solver`** : Améliore `edge_aware_heuristic_solver` en ajoutant une condition supplémentaire qui vérifie que les pièces sur les bords sont complètement résolues (avec zéro ouverture) avant de les retirer de la liste à traiter, augmentant ainsi la robustesse du solveur.

- **`basic_rotation_optimization_solver`** : Applique des rotations pour minimiser les ouvertures sans heuristiques avancées ni gestion spécifique des bords ou des coins.


# Tester les solveurs
```
python new_main.py --solver heuristic_openings_solver --rows 3 --cols 3 --seed 42
```

# Implementation
- [x] Écrire une fonction qui, étant donné une taille de plateau, génère une position de départ pour le jeu. Assurez-vous que le problème a au moins une solution.  
   - [x] Fonction créée pour générer une position de départ pour le jeu : generate_problem(state)
   - [x] Fonction créée pour générer une grille solution : generate_state_solution(rows, columns)
   - [x] Fonction créee pour mélanger une grille solution afin de créer un état initial : _randomize_state(state)
   - [x] Fonction créee pour mettre à jour les ouvertures de toutes les cellules d'un état : _update_openings_whole_state(state)
   - [x] Fonction créee pour créer un tuple indiquant la profondeur de l'état et l'état lui-même : wrap_initial_state(state)

2. [x] (Optional) Write a function drawing/updating the game on the screen. You should have the neces-
sary material to do it rather quickly.
3. [x] Write a function that verify if a state is terminal.
4. Implement the final function searching for a solution of a given problem.
   
   - Modeling
     - [ ] States
       - State
         - List[Cell]
       - Cell
         - t :: str (type of the piece)
         - r :: int (current rotation of the piece)
         - z :: int (number of openings)
     - [ ] Initial State
       - TheConnectionGame :: State (The initial state for the given game to solve is all the pieces are placed in a random rotation and the circuit is not secured.) 
     - [ ] Final States
       - is_solved() :: State -> bool (A final state consists of any situation where: the circuit is completely safe, i.e. the number of openings of each part is 0)
     - [ ] Operations
       - [ ] GameOperation
         - [ ] rotate :: Cell -> Cell
 - Solving
   - connection_game_solver :: [GameOperation, State] the found solutions to TheConnectionGame
  
5. [ ] Incorporate the heuristic(s) defined during the preliminary study into your search.
6. [ ] Using a sufficiently large grid, perform a comparative analysis between your first solution and the
different heuristic(s) that you proposed.