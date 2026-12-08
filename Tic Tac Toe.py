from random import randrange


def display_board(board):
    print("+-------"*3+'+')
    for row in board:
        print("|       "*3 +'|')
        print("|   "+"   |   ".join(str(cell) for cell in row)+"  |")
        print("|       "*3+"|")
        print("+-------"*3+'+')

def enter_move(board):
    while True:
        try:
            move=int(input("Enter move (1-9): "))
        except ValueError:
            print("Invalid Input! Please enter a whole number(1-9)")
            continue
        except EOFError:
            exit()
        
        if move<1 or move>9:
            print("Number must be between 1-9")
            continue

        row=((move-1)//3)
        col=(move-1)%3
        
        if board[row][col] in ('X','O'):
            print("Square occupied. Try another one.")
            continue
        
        board[row][col]='O'
        break


def make_list_of_free_fields(board):
    free=[]
    for r in range(3):
        for c in range(3):
            if board[r][c] not in ('X','O'):
                free.append((r,c))
    return free


def victory_for(board, sign):
    for i in range(3):
        if all(board[i][j]==sign for j in range(3)):
            return True
        if all(board[j][i]==sign for j in range(3)):
            return True
    if all(board[i][i]==sign for i in range(3)):
        return True
    if all(board[i][2-i]==sign for i in range(3)):
            return True
    return False

def draw_move(board):
    free=make_list_of_free_fields(board)
    r,c=free[randrange(len(free))]
    board[r][c]='X'
    
def main():
    board=[[3*r+c+1 for c in range(3)] for r in range(3)]
    board[1][1]="X"
    display_board(board)
    
    while True:
        enter_move(board)    # User Turn
        display_board(board)
        if victory_for(board,'O'):
            print("You Won!")
            break
        if not make_list_of_free_fields(board):
            print("Tie!")
            break
        
        draw_move(board)      #Computer's Turn
        display_board(board)
        if victory_for(board,'X'):
            print("The Computer Won!")
            break
        if not make_list_of_free_fields(board):
            print("Tie!")
            break
        
main()