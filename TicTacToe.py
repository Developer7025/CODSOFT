import random
rows = 3
cols = 3

global BOARD
BOARD = [[0,0,0],
         [0,0,0],
         [0,0,0] ] 

player = 1

def display():
    Row = [0,0,0]
    for row in range(rows) :
        for col in range(cols) :
            if BOARD[row][col] == 0 :
                Row[col] = " "
            
            elif BOARD[row][col] == 1 :
                Row[col] = "X"
            
            elif BOARD[row][col] == 2 :
                Row[col] = "O"
            
        print("|" + str(Row[0]) +"|" + str(Row[1])  + "|" + str(Row[2]) + "|")


def check_if_win(player ,board = BOARD):
    for row in range(rows) :
        if board[row][0] == player == board[row][1] == board[row][2] :
            return True

    for col in range(cols) :
        if board[0][col] ==  board[1][col] ==  board[2][col] == player :
            return True
        
    if board[0][0] == board[1][1] == board[2][2] == player :
        return True
     
    if board[0][2] == board[1][1] == board[2][0] == player :
        return True

    return False

def is_full(board = BOARD):
    for row in range(rows):
        for col in range(cols) :
            if board[row][col] == 0 :
                return False
    return True

def mark_slot(row , col , player):
    BOARD[row][col] = player

def mark_slot(move , player):
    BOARD[move[0]][move[1]] = player

def slot_available(row, col) :
    if BOARD[row][col] == 0 :
        return True
    return False

def player_input():
    row = int(input("Enter Row : "))
    col = int(input("Enter Col : "))
    row -= 1
    col -= 1
    if 0<= row <=2 and 0<= col <=2 :
        if slot_available(row , col) :
            return row  , col 
        else :
            print("No Empty...")
            return player_input()
    else :
        print("Invaild input enter row,col from 1, 2, 3 ")
        return player_input()

def minimax(board , depth , is_max):
    if check_if_win(1, board):
        return -1
    elif check_if_win(2 , board):
        return 1
    elif is_full(board):
        return 0
    
    if is_max :
        bestscore = float("-inf")
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == 0:
                    board[row][col] = 2 
                    score = minimax(board , depth+1 , False)
                    board[row][col] = 0
                    bestscore = max(score, bestscore)
        return bestscore

    else:
        bestscore = float("inf")
        for row in range(rows):
            for col in range(cols):
                if board[row][col] == 0:
                    board[row][col] = 1 
                    score = minimax(board , depth+1 ,True)
                    board[row][col] = 0
                    bestscore = min(score, bestscore)
        return bestscore
def robot():

    bestscore = float("-inf")
    move = [-1,-1]
    for row in range(rows):
            for col in range(cols):
                if BOARD[row][col] == 0:
                    BOARD[row][col] = 2
                    score = minimax(BOARD , 0 ,False)
                    BOARD[row][col] = 0
                    if score > bestscore :
                        move = row , col
                        bestscore = score
    print(bestscore , move)
    return move

def print_instructions():
    print('''Input need to be both row and col
          Row  = 1,2,3
          Col = 1,2,3
          ''')

gameOver = False
exit = False

print_instructions()
display()
while True:

    mark_slot(player_input(), player)
    display()
    if check_if_win(player) :
        gameOver = True
        print("Player wins")
        break
    elif is_full() :
        gameOver = True
        print("Tie")
        break
    player = player%2 + 1
    print("AI's turn")
    mark_slot(robot(), player)
    display()
    if check_if_win(player) :
        gameOver = True
        print("AI wins")
        break
    elif is_full() :
        gameOver = True
        print("Tie")
        break
    player = player%2 + 1
