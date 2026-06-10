"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]



def player(board):
    X_no =0
    O_no =0
    for i in range(len(board)):
        for j in range(3):
            if board[i][j] == X:
                X_no += 1
            if board[i][j] == O:
                O_no += 1


    if X_no == O_no:
        return X
    if X_no > O_no:
        return O
    
    


def actions(board):
    options = set()
    
    for i in range(len(board)):
        for j in range(3):
            if board[i][j] == EMPTY:
                options.add((i,j))
    
    return options

def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    m,n = action

    new_board = copy.deepcopy(board)
    new_board[m][n] = player(board)

    return new_board

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for i in range(3):
        if board[i][0] == board [i][1] == board[i][2] == X:
            return X
        if board[i][0] == board [i][1] == board[i][2] == O:
            return O
        if board[0][i] == board [1][i] == board[2][i] == X:
            return X
        if board[0][i] == board [1][i] == board[2][i] == O:
            return O
    if board[0][2] == board [1][1] == board[2][0] == X:
        return X
    if board[0][2] == board [1][1] == board[2][0] == O:
        return O
    if board[0][0] == board [1][1] == board [2][2] == X:
        return X
    if board[0][0] == board [1][1] == board [2][2] == O:
        return O

    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) == None:
        for i in range(3):
            for j in range(3):
                if board[i][j] == None:
                    return False
        return True
    
    return True



def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if winner(board) == X:
        return 1
    if winner(board) == O:
        return -1
    return 0
    


def minimax(board):
    if terminal(board):
        return None
    
    if player(board) == X:
        bestval = -2
        bestplay = None
        for action in actions(board):
            v = min_value(result(board, action))
            if v > bestval:
                bestval = v
                bestplay = action

    if player(board) == O:
        bestval = 2
        bestplay = None
        for action in actions(board):
            v = max_value(result(board, action))
            if v < bestval:
                bestval = v
                bestplay = action

    return bestplay


def max_value(board):
    v = -2
    if terminal(board):
        return utility(board)
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v  # <-- moved outside loop


def min_value(board):
    v = 2
    if terminal(board):
        return utility(board)
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v  # <-- moved outside loop