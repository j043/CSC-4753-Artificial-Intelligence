# Othello
#
# Name: Jennifer Wright
# CWID: 10396439
# Date: 11/03/2026
# Assignment: 3
# Description: A Python Othello game powered by the minimax algorithm and alpha-beta pruning, 
#              with demonstration of how the game's search works.

# constants for the player colors and empty positions 
EMPTY = "."
BLACK = "B"
WHITE = "W"

## constants for directions:
DIRECTIONS = [ 
    (-1, -1),   # up, left 
    (-1, 0),    # up
    (-1, 1),    # up, right 
    ( 0, -1),   # left
    ( 0, 1),    # right
    ( 1, -1),   # down, left
    ( 1, 0),    # down 
    ( 1, 1)     # down, right 
]

def createBoard():
    board = []

    # fill board with empty discs 
    for i in range(8):
        row = [EMPTY] * 8
        board.append(row)

    # set white and black starting discs 
    board[3][3] = WHITE
    board[4][4] = WHITE
    board[3][4] = BLACK
    board[4][3] = BLACK

    return board

def displayBoard(board):
    # board header 
    print("    A B C D E F G H")
    print("  *-----------------*")

    for row in range(8):
        # for every row, combine each individual square into a string with spaces between
        squares = " ".join(board[row])
        print(f"{row + 1} | {squares} |")

    # board footer 
    print("  *-----------------*")

def isOnBoard(row, column):
    return 0 <= row < 8 and 0 <= column < 8

# check the flipped discs as a result of a move 
def flippedDiscs(board, row, column, color):
    # if the desired move is off the board, return an empty list to say the move is illegal 
    if isOnBoard(row, column) == False: return []

    # likewise illegal if the desired move has a piece on it already
    if board[row][column] != EMPTY: return []

    if color == BLACK: opponent = WHITE
    else: opponent = BLACK

    # keep track of which discs are flipped by this move 
    discs = []

    # for every possible direction around the desired move
    for rowChange, columnChange in DIRECTIONS:
        # move in this direction 
        currentRow = row + rowChange
        currentColumn = column + columnChange

        # keep track of all flipped discs in this direction  
        possibleFlips = []

        # while we are on the board and on an opponent's disc 
        while (isOnBoard(currentRow, currentColumn) and board[currentRow][currentColumn] == opponent):
            # save the position of the captured disc and move further in this direction
            possibleFlips.append((currentRow, currentColumn))
            currentRow += rowChange
            currentColumn += columnChange
            # the loop is broken when we encounter our own disc, we run out of room on the board, or we hit the end of the board
        
        # if the loop was broken because we hit our own disc, add those positions to the list of flipped discs
        if (isOnBoard(currentRow, currentColumn) and board[currentRow][currentColumn] == color):
            # use extend instead of append because possibleFlips is a list :) 
            discs.extend(possibleFlips)

    return discs
    
def makeMove(board, row, column, color):
    discs = flippedDiscs(board, row, column, color)
    if discs == []: return False # illegal move 

    # move to desired position and flip all captured discs 
    board[row][column] = color 

    for flipRow, flipColumn in discs:
        board[flipRow][flipColumn] = color 

    return True
    




board = createBoard()
print(makeMove(board, 2, 3, BLACK))
displayBoard(board)