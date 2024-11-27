# Projet IA - implementation

# Installation
```
sudo apt-get install python3-tk python3-pil python3-pil.imagetk
```

# Implementation
- [ ] Écrire une fonction qui, étant donné une taille de plateau, génère une position de départ pour le jeu. Assurez-vous que le problème a au moins une solution.  
   - [x] Fonction créée pour générer une position de départ pour le jeu : generate_problem(state)
   - [x] Fonction créée pour générer une grille solution : generate_state_solution(rows, columns)
   - [x] Fonction créee pour mélanger une grille solution afin de créer un état initial : _randomize_state(state)
   - [x] Fonction créee pour mettre à jour les ouvertures de toutes les cellules d'un état : _update_openings_whole_state(state)
   - [x] Fonction créee pour créer un tuple indiquant la profondeur de l'état et l'état lui-même : wrap_initial_state(state)

2. (Optional) Write a function drawing/updating the game on the screen. You should have the neces-
sary material to do it rather quickly.
3. Write a function that verify if a state is terminal.
   - [ ] In progress...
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
  
5. Incorporate the heuristic(s) defined during the preliminary study into your search.
6. Using a sufficiently large grid, perform a comparative analysis between your first solution and the
different heuristic(s) that you proposed.