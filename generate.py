import random
from operator import truediv
from typing import List, Tuple


# def generate_grid() -> list[list[tuple]]:
#     """
#     1: X
#     2: None
#     3: L
#     4: r
#     5: I
#     6: T
#     :return: a grid that contains a solution but not found
#     """
#     return [
#     [(5,1,1),(3,4,1),(4,1,0),(6,3,1),(3,4,1)],
#     [(4,3,0),(1,1,3),(6,1,0),(6,1,1),(5,1,2)],
#     [(4,1,1),(6,3,1),(6,3,1),(3,2,0),(5,2,1)],
#     [(3,2,1),(1,1,2),(5,1,1),(6,4,1),(6,4,2)],
#     [(2,1,0),(4,1,1),(2,1,0),(4,3,0),(3,4,1)],
# ]

def generate_grid() -> list[list[tuple]]:
    """
    1: +
    2: V
    3: L
    4: r: robinet
    5: I
    6: T
    :return: a grid that contains a solution but not found
    """
    # return [
    # [('I',1,1),('L',4,1),('r',1,0),('T',3,1),('L',4,1)],
    # [('r',3,0),('+',1,3),('T',1,0),('T',1,1),('I',1,2)],
    # [('r',1,1),('T',3,1),('T',3,1),('L',2,0),('I',2,1)],
    # [('L',2,1),('+',1,2),('I',1,1),('T',4,1),('T',4,2)],
    # [('V',1,0),('r',1,1),('V',1,0),('r',3,0),('L',4,1)],
    # ]
    return [
        [('I', 2, 0), ('L', 3, 0), ('r', 4, 0), ('T', 3, 0), ('L', 3, 0)],
        [('r', 4, 0), ('+', 1, 0), ('T', 3, 0), ('T', 4, 0), ('I', 1, 0)],
        [('r', 1, 0), ('T', 2, 0), ('T', 1, 0), ('L', 4, 0), ('I', 1, 0)],
        [('L', 1, 0), ('+', 1, 0), ('I', 2, 0), ('T', 3, 0), ('T', 4, 0)],
        [('V', 1, 0), ('r', 3, 0), ('V', 1, 0), ('r', 3, 0), ('L', 1, 0)],
    ]

def randomised_grid(grid):
    map(map(random.randrange(0, 4) for (_,r,_) in l) for l in grid)

def is_close(cell) :
    if cell[2] == 0:
        return True
    return False

def is_terminal_state(state):
    return all(all(o == 0 for (_, _, o) in l) for l in state)

def create_tree_from_grid(grid: list[list[tuple]]):
    """
    Create a searchable tree in order to find a solution from an initial grid
    :param grid: a grid that contains a solution but not found:
    """
    ...

def solve_from_tree() -> list[tuple[tuple[int, int], int]]:
    """
    :return: a list with all required operation to solve the problem
    [((x,y),r) for e in E]
    """

if __name__ == "__main__":
    grid = generate_grid()
    print(grid)
    grid_r = randomised_grid(grid)
    print(grid_r)
    state = is_terminal_state(grid)
    print(f"State: {state}")
