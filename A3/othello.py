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

CORNERS = [
    (0, 0),     # upper left
    (0, 7),     # upper right
    (7, 0),     # bottom left
    (7, 7)      # bottom right
]

######################### SCREEN AND BOARD FUNCTIONS ###################################
# I googled this, basically it clears the screen, sets your curser at 
# the top left of the screen, and sends the output immediately instead of waiting 
def clearScreen(): 
    print("\033[2J\033[H", end="", flush=True)

def createBoard():
    board = [] # the board is a 2D list 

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
    print("  *-----------------*\n")

################################## GAME FUNCTIONS #################################################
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
            # the loop is broken when we encounter our own disc, we run out of room on the board, or we hit an empty square
        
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

# helper to print moves in this format: B:D4
def moveLabel(row, column, color):
    return f"{color}:{'ABCDEFGH'[column]}{row+1}"

# figure out where a user wants to move based on stdin
def parseMove(userIn):
    userIn = userIn.strip().upper()

    # invalid user inputs
    if len(userIn) != 2: return None
    if userIn[0] not in "ABCDEFGH" or userIn[1] not in "12345678": return None

    column = "ABCDEFGH".index(userIn[0])
    row = "12345678".index(userIn[1])

    return row, column

def copyBoard(board):
    # create a copy of each row and store that in a new board (which is a list) 
    return [row[:] for row in board]

########################################## AI AND HEURISTIC FUNCTIONS ##########################################
# evaluate how well the AI is doing in comparison to the human player. THIS IS WHERE MY HEURISTIC LIVES! 
def evalBoard(board, aiColor):
    if aiColor == BLACK: opponent = WHITE 
    else: opponent = BLACK

    blackScore, whiteScore = getScore(board)

    # calculate how many more discs the AI has over the player 
    if aiColor == BLACK: discDifference = blackScore - whiteScore
    else: discDifference = whiteScore - blackScore

    # calculate how many more options the AI has for legal moves 
    mobilityDifference = (len(legalMoves(board, aiColor)) - len(legalMoves(board, opponent)))

    # how many corners the AI has over the player 
    cornerDifference = 0 

    for row, column in CORNERS:
        # if and elif must be explicit to exclude empty corners from counting towards anyone
        if board[row][column] == aiColor: cornerDifference += 1
        elif board[row][column] == opponent: cornerDifference -= 1

    # corners are worth 25 points, extra available moves are worth 5, and extra discs are worth 1
    # these are tunable weights to determine the value of certain choices!
    # the weights were chosen somewhat arbitrarily. my lucky number is 5 
    return discDifference + (5 * mobilityDifference) + (25 * cornerDifference)

# choose the move that gives the best score (pruning on by default, debug mode off by default) 
def chooseMove(board, depth, aiColor, pruning=True, debug=False):
    # create a dictionary so all recursive minimax calls can update one shared counter 
    searchStates = {"states": 1}
    if aiColor == BLACK: opponent = WHITE
    else: opponent = BLACK

    bestMove = None 
    bestScore = float("-inf")

    for row, column in legalMoves(board, aiColor):
        trialBoard = copyBoard(board)
        makeMove(trialBoard, row, column, aiColor)

        score = minimax(trialBoard, depth - 1, opponent, aiColor, searchStates, float("-inf"), float("inf"), pruning, debug, [moveLabel(row, column, aiColor)])
        if debug: print(f"Candidate {moveLabel(row, column, aiColor)} " f"| MINIMAX: {score}")
        if score > bestScore:
            bestScore = score
            bestMove = (row, column)

    print(f"States examined: {searchStates['states']}")
    return bestMove

# implementation of the minimax algorithm
def minimax(board, depth, playerColor, aiColor, searchStates, alpha, beta, pruning, debug, path):
    # look up the count stores under states dictionary and increase it by one 
    searchStates["states"] += 1
    
    if playerColor == BLACK: opponent = WHITE 
    else: opponent = BLACK

    moves = legalMoves(board, playerColor)

    # if neither player can move, the game is finished 
    if not moves and not legalMoves(board, opponent): 
        blackScore, whiteScore = getScore(board)

        if aiColor == BLACK: difference = blackScore - whiteScore
        else: difference = whiteScore - blackScore

        # note: these values were also chosen somewhat arbitrarily, they just needed to be very large or very small
        if difference > 0: score = 10000 # win value must outweigh any heuristic total 
        elif difference < 0: score = -10000 # loss value must be lower than any heuristic total 
        else: score = 0

        if debug: print(f"{' -> '.join(path)} | GAME OVER: {score}")
        return score

    # if search depth has been reached, estimate this position's value
    if depth == 0: 
        score = evalBoard(board, aiColor)
        if debug: print(f"{' -> '.join(path)} | HEURISTIC: {score}")
        return score

    # if the current player cannot move, pass without placing a disc. This leaves search depth the same!
    if not moves: return minimax(board, depth, opponent, aiColor, searchStates, alpha, beta, pruning, debug, path + [f"{playerColor}:PASS"]) # keep track of the move history with the pass

    # MAXIMIZING LOOP #
    if playerColor == aiColor: # if it's the AI's turn in the current search position
        bestScore = float("-inf")
        # try a bunch of moves and get the best score 
        for row, column in moves:
            # for each legal move, copy the board and apply that move 
            trialBoard = copyBoard(board)
            makeMove(trialBoard, row, column, playerColor)
            # recursively evaluate the opponents turn with one fewer move to search 
            score = minimax(trialBoard, depth - 1, opponent, aiColor, searchStates, alpha, beta, pruning, debug, path + [moveLabel(row, column, playerColor)]) # keep track of the move history with the AI's move
            bestScore = max(bestScore, score)
            if pruning: 
                alpha = max(alpha, bestScore)
                if alpha >= beta:
                    if debug: print(f"{' -> '.join(path)} | CUTOFF: "f"alpha={alpha}, beta={beta}")
                    break
        return bestScore
    
    # MINIMIZING LOOP #
    else:
        bestScore = float("inf")
        for row, column in moves:
            trialBoard = copyBoard(board)
            makeMove(trialBoard, row, column, playerColor)
            score = minimax(trialBoard, depth - 1, opponent, aiColor, searchStates, alpha, beta, pruning, debug, path + [moveLabel(row, column, playerColor)]) # keep track of the move history with the player's move 
            bestScore = min(bestScore, score)
            if pruning: 
                beta = min(beta, bestScore)
                if alpha >= beta:
                    if debug: print(f"{' -> '.join(path)} | CUTOFF: " f"alpha={alpha}, beta={beta}")
                    break
        return bestScore

########################################### MAIN GAME LOOP #####################################################################
def playOthello():
    board = createBoard()
    color = BLACK # black moves first

    # setup loop to select AI color
    while True:
        # choose between two human players, AI as Black, or AI as White
        choice = input("Choose the AI color: B for black, W for white, or H for two human players: ").strip().upper()
        if choice in ("B", "W", "H"):
            break
        print("Please enter B, W, or H.")
    if choice == "H": aiColor = None
    else: aiColor = choice 

    depth = 3

    # game loop
    while True:
        clearScreen()
        displayBoard(board)
        blackScore, whiteScore = getScore(board)
        print(f"Black's Score: {blackScore}     White's Score: {whiteScore}\n")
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
            input("Press ENTER to continue...")
            continue 

        if color == aiColor:
            # ask user for search depth
            while True: 
                userIn = input("Choose the AI's search depth (ENTER keeps the current depth): ").strip()
                if userIn =="": break
                if userIn.isdecimal() and int(userIn) >= 1: 
                    depth = int(userIn)
                    break
                print("Please enter a whole number greater than or equal to 1.")

            # ask user if they want to enable alpha beta pruning
            while True:
                userIn = input("Would you like to enable alpha-beta pruning? [Y/N]: ").strip().upper()
                if userIn == "Y":  
                    pruning = True
                    break
                elif userIn == "N": 
                    pruning = False
                    break
                print("Please enter either Y or N.")

            # ask user if they want to enable debug mode
            while True:
                userIn = input("Would you like to enable debug mode? [Y/N]: ").strip().upper()
                if userIn == "Y":
                    debug = True
                    break
                elif userIn == "N":
                    debug = False
                    break

                print("Please enter either Y or N.")

            row, column = chooseMove(board, depth, aiColor, pruning=pruning, debug=debug)
            makeMove(board, row, column, color)
            moveName = "ABCDEFGH"[column] + str(row + 1)
            print(f"AI plays {moveName}!")
            input(f"\nPress ENTER to continue...")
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
            input("\nPress ENTER to continue...")
            continue

        row, column = move

        # illegal move 
        if not makeMove(board, row, column, color):
            print("That move is illegal. You must capture at least ONE opponent disc.")
            input("\nPress ENTER to continue...")
            continue

        color = opponent # switch players 

    print("Game over!")
    if blackScore > whiteScore: print("Black wins! Good job!")
    elif whiteScore > blackScore: print("White wins! Good job!")
    else: print("Both players tied!")

# make the game start automatically when this file is executed, I also googled this 
if __name__ == "__main__": playOthello()
