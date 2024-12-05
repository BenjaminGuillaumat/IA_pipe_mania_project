# Projet IA - implementation

# Installation
```
pip install pillow
# ci pillow suffit pas
sudo apt-get install python3-tk python3-pil python3-pil.imagetk
```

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
python new_main.py --solver pruning_solver_80_percent --rows 50 --cols 50 --seed 42
```