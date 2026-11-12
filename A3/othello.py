# Othello
#
# Name: Jennifer Wright
# CWID: 10396439
# Date: 11/03/2026
# Assignment: 3
# Description: A Python Othello game powered by the minimax algorithm and alpha-beta pruning, 
#              with demonstration of how the game's search works.

import os # I wanted to clear the screen between plays haha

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

def clearScreen():
    os.system("cls" if os.name == "nt" else "clear")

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

# find all the legal moves on the current board 
def legalMoves(board, color):
    moves = []

    for row in range(8):
        for column in range(8):
            if flippedDiscs(board, row, column, color):
                moves.append((row, column))

    return moves

def getScore(board):
    blackScore = 0
    whiteScore = 0

    for row in board:
        blackScore += row.count(BLACK)
        whiteScore += row.count(WHITE)

    return blackScore, whiteScore

# figure out where a user wants to move based on stdin
def parseMove(userIn):
    userIn = userIn.strip().upper()

    # invalid user inputs
    if len(userIn) != 2: return None
    if userIn[0] not in "ABCDEFGH" or userIn[1] not in "12345678": return None

    column = "ABCDEFGH".index(userIn[0])
    row = "12345678".index(userIn[1])

    return row, column

# TWO PERSON GAME LOOP #
def playOthello():
    board = createBoard()
    color = BLACK # black moves first

    while True:
        clearScreen()
        displayBoard(board)
        blackScore, whiteScore = getScore(board)
        print(f"Black's Score: {blackScore}     White's Score: {whiteScore}")
        moves = legalMoves(board, color)

        if color == BLACK: opponent = WHITE
        else: opponent = BLACK

        # if there are no legal moves for the current player
        if not moves: 
            # if there are no legal moves for ANYONE
            if not legalMoves(board, opponent):
                break # break out of the game loop

            print(f"{color} has no legal moves and must pass. Switching colors and moving on to the next turn...")
            color = opponent 
            continue 

        # request the user for their move choice  
        userIn = input(f"{color}'s turn. Please enter your desired move like COLUMNROW, such as D3 or F1. You may also press Q to quit. Type here: ")
        if userIn.strip().upper() == "Q": 
            print("Bye Bye!")
            return

        move = parseMove(userIn)

        # bad user input
        if move is None: 
            print("Invalid format! Please type a column A through H, and a row 1 through 8.")
            input("Please press ENTER to continue...")
            continue

        row, column = move

        # illegal move 
        if not makeMove(board, row, column, color):
            print("That move is illegal. You must capture at least ONE opponent disc.")
            input("Please press ENTER to continue...")
            continue

        color = opponent # switch players 

    print("Game over!")
    if blackScore > whiteScore: print("Black wins! Good job!")
    elif whiteScore > blackScore: print("White wins! Good job!")
    else: print("Both players tied!")

# make the game start automatically when this file is executed
if __name__ == "__main__": playOthello()