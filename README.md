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

- **`simple_edge_solveur`** : Affine la gestion des bords et des coins en ajoutant une vérification pour s'assurer que les cellules sont entièrement résolues (avec zéro ouverture) avant de les retirer.


# Tester les solveurs
```
python new_main.py --solver pruning_solver_80_percent --rows 50 --cols 50 --seed 42
```