import random

def enter_board(board):
    for row in board:
        print("|".join(row))
        print("-"*15)   # больше, потому что 4 клетки

def player_move(board,row,col,player):
    if board[row][col] == " - ":
        board[row][col] = player
    else:
        print("Эта клетка занята, попробуй другую")
        get_move(board,player)

def get_move(board,player):
    get = input("Введите индекс строки и столбца через пробел (0-3):").split()
    row, col = int(get[0]), int(get[1])
    player_move(board,row,col,player)

def is_board_full(board):
    for row in board:
        if " - " in row:
            return False
    return True

def check_win(board):
    size = 4
    # Проверка строк
    for row in range(size):
        if board[row][0] == board[row][1] == board[row][2] == board[row][3] != " - ":
            return board[row][0]
    # Проверка столбцов
    for col in range(size):
        if board[0][col] == board[1][col] == board[2][col] == board[3][col] != " - ":
            return board[0][col]
    # Проверка диагоналей
    if board[0][0] == board[1][1] == board[2][2] == board[3][3] != " - ":
        return board[0][0]
    if board[0][3] == board[1][2] == board[2][1] == board[3][0] != " - ":
        return board[0][3]

    return None

def comp_move(board,player):
    row = random.randint(0,3)
    col = random.randint(0,3)
    print(f"Ход компьютера: {row} {col}")
    if board[row][col] == " - ":
        board[row][col] = player
    else:
        comp_move(board,player)

player = " X " # первый игрок
board = [[" - " for _ in range(4)] for _ in range(4)]

while True:
    enter_board(board)
    print(f"Ход игрока:{player}")
    
    if player == " X ":
        get_move(board,player)
    else:
        comp_move(board,player)

    if check_win(board):
        enter_board(board)
        print(f"Победил {check_win(board)}")
        break
    
    if is_board_full(board):
        enter_board(board)
        print("Ничья!!!")
        break
    
    player = " O " if player == " X " else " X "
