from random import randrange

board = [[1, 2, 3], [4, "X", 6], [7, 8, 9]]

def display_board(board):
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|  ", board[0][0], "  |  ", board[0][1], "  |  ", board[0][2], "  |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|  ", board[1][0], "  |  ", board[1][1], "  |  ", board[1][2], "  |")
    print("|       |       |       |")
    print("+-------+-------+-------+")
    print("|       |       |       |")
    print("|  ", board[2][0], "  |  ", board[2][1], "  |  ", board[2][2], "  |")
    print("|       |       |       |")
    print("+-------+-------+-------+")


def enter_move(board):
    num = int(input("Please input the number of your next move: "))
    
    if num <= 3:
        board[0][num-1] = "O"
    elif num <= 6:
        board[1][num-4] = "O"
    else:
        board[2][num-7] = "O"
    
    display_board(board)
    

def make_list_of_free_fields(board):
    free_squares = []
    n = 0
    for i in board:
        for j in i:
            if type(j) is int:
                free_squares.append((n, j))
        n += 1
    return free_squares
    

def victory_for(board):
    global gameOngoing
    winning_fields = (("O", "O", "O"),("X", "X", "X"))
    current_fields = []
    
    current_fields.append((board[0][0], board[0][1], board[0][2]))
    current_fields.append((board[1][0], board[1][1], board[1][2]))
    current_fields.append((board[2][0], board[2][1], board[2][2]))
    current_fields.append((board[0][0], board[1][0], board[2][0]))
    current_fields.append((board[0][1], board[1][1], board[2][1]))
    current_fields.append((board[0][2], board[1][2], board[2][2]))
    current_fields.append((board[0][0], board[1][1], board[2][2]))
    current_fields.append((board[2][0], board[1][1], board[0][2]))
    
    for i in current_fields:
        if i in winning_fields:
            print("Player", i[0], "has won!")
            gameOngoing = False
            break


def draw_move(board):
    done = False
    
    while not done:
        num = randrange(9)
        if num <= 2:
            if type(board[0][num]) is int:
                done = True
                board[0][num] = "X"
        elif num <= 5:
            if type(board[1][num-3]) is int:
                done = True
                board[1][num-3] = "X"
        else:
            if type(board[2][num-6]) is int:
                done = True
                board[2][num-6] = "X"
                
    display_board(board)
    
def main():
    global gameOngoing
    display_board(board)

    while gameOngoing:

        enter_move(board)
        draw_move(board)
        victory_for(board)

        if make_list_of_free_fields(board) == [] and gameOngoing:
            print("It's a draw!")
            gameOngoing = False
        
gameOngoing = True
main()