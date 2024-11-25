#! /bin/python3
# vim: set fileencoding=utf-8
#
# (c) February 28, 2019, July 20, 2022, José Martinez, Polytech Nantes, University of Nantes
#
# Licence:  proprietary
# The use of this library is not authorised outside the Polytechnic School of the University of Nantes.
#


__all__ = ['solver']


from binascii import Error
from typing import TypeVar, Callable, Tuple, List


State       = TypeVar('State')
Description = TypeVar('Description')
Cost        = TypeVar('Cost')
Transition  = Tuple[Description, State, Cost]
Solution    = List[Transition]


def solver(transformations: Callable[[State], List[Transition]],
           isFinal: Callable[[State], bool],
           state: State) -> List[Solution]:
    """
    A very basic backtracking solver.

    :param transformations: The function that returns the successors of a given state.
    :param isFinal: A predicate that determines whether a state is a solution.
    :param state: A state from which to explore the state graph of the problem.
    :return: A list of alternative solutions.
    """
    if isFinal(state):  # Base case: if the current state is a solution
        return [[]]  # Return a list containing an empty solution

    # Recursive case: explore all possible transitions from the current state
    solutions = []
    for (description, next_state, cost) in transformations(state):
        for sub_solution in solver(transformations, isFinal, next_state):
            # Build solutions by appending the current transition to sub-solutions
            solutions.append([(description, next_state, cost)] + sub_solution)
            # raise Error(f"Chef regarde: {(description, next_state, cost)}")

    return solutions


if __name__ == "__main__":
    pass

