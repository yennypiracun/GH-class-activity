# Player1.py
#
# author: Stephen Adams
# date  : 2024-10-19
#
# This file contains the code for Player 1 in a Tic-Tac-Toe game. It is intentionally not simplified or generalized to
# attempt to avoid merge conflicts between the partners.
import random
import sys
sys.path.insert(0, r'C:\Users\000945676\Documents\Programming-Fundamentals\Tic-Tac-Toe-Example')
import Player1

def getValue( board, position ):
    """
    Returns the value at the given position on the board, from the simple 1-9 index.
    """
    return board[ (position - 1) // 3 ][ (position - 1) % 3 ]

def findWinningMove(board, mark):
    """
    Finds an empty position that would complete a winning line for the given mark.

    Returns the 1-based position of a winning move, or None if no such move exists.
    """
    winningLines = (
        (1, 2, 3), (4, 5, 6), (7, 8, 9),
        (1, 4, 7), (2, 5, 8), (3, 6, 9),
        (1, 5, 9), (3, 5, 7)
    )

    for line in winningLines:
        emptyPosition = None
        marksInLine = 0

        for position in line:
            value = getValue(board, position)
            if value == mark:
                marksInLine += 1
            elif value == " ":
                emptyPosition = position

        if marksInLine == 2 and emptyPosition is not None:
            return emptyPosition

    return None


def getMove(board):
    """
    Determines the next move for Player 1. Player 1 will always be 'X'.
    
    Since studnets will not have yet learned lists, we will use indicies 1-9 to represent the Tic-Tac-Toe board as follows:

        1 | 2 | 3
        ---------
        4 | 5 | 6
        ---------
        7 | 8 | 9

    To avoid requring list notation in this function, we will use the getValue function to get the value at a given position.

    Parameters:
    board (list of list of str): The current state of the Tic-Tac-Toe board.

    Returns:
    integer: The index of the next move between 1 and 9.
    """
    
    winningMove = findWinningMove(board, "X")
    if winningMove is not None:
        return winningMove

    blockingMove = findWinningMove(board, "O")
    if blockingMove is not None:
        return blockingMove

    if getValue(board, 5) == " ":
        return 5

    for position in range(1, 10):
        if getValue(board, position) == " ":
            return position

    return None

lines = ((1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 4, 7), (2, 5, 8), (3, 6, 9), (1, 5, 9), (3, 5, 7))
def board_for(line, mark, empty):
    board = [[' ' for _ in range(3)] for _ in range(3)]
    for pos in line:
        if pos != empty:
            board[(pos - 1) // 3][(pos - 1) % 3] = mark
    return board
for mark, opponent in (('X', 'O'), ('O', 'X')):
    for line in lines:
        for empty in line:
            board = board_for(line, mark, empty)
            result = Player1.findWinningMove(board, mark)
            assert result == empty, (mark, line, empty, result)
            move = Player1.getMove(board)
            expected = empty if mark == 'X' else empty
            assert move == expected, (mark, line, empty, move)
board = [[' ' for _ in range(3)] for _ in range(3)]
assert Player1.getMove(board) == 5
print('PASS: all row/column/diagonal win patterns, immediate blocking, and center opening')
