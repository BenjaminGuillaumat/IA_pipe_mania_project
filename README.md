# Projet IA - implementation

# Installation
```
sudo apt-get install python3-tk python3-pil python3-pil.imagetk
```

# Implementation
- [ ] Write a function that, given a board size, generate a starting game position. Make sure that the
problem has at least one solution.
    - [x] function created to generate a fixed 5*5 set (thanks to the solution)  
    - [x] function created to mix the rotations of all the cells in the set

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