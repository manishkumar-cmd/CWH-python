# write a code for tic tac toe game
# 1. create a 3x3 board
# 2. players take turns to place their marks (X or O)
# 3. check for a win condition (3 in a row, column, or diagonal)
# 4. check for a draw condition (board is full)
# 5. display the board after each move
# 6. display the winner or draw message
# 7. allow players to play again


board=[[" " for _ in range(3)] for _ in range(3)]

def print_board(board):
    for row in board:
        print("|".join(row))
        print("-"*5)

def check_win(board,player):
    for i in range(3):
        if all(board[i][j]==player for j in range(3)):
            return True
        if all(board[j][i]==player for j in range(3)):
            return True
    if all(board[i][i]==player for i in range(3)):
        return True
    if all(board[i][2-i]==player for i in range(3)):
        return True
    return False

def check_draw(board):
    for row in board:
        if " " in row:
            return False
    return True

def play_game():
    player="X"
    while True:
        print_board(board)
        row=int(input("Enter row number (0,1,2): "))
        col=int(input("Enter column number (0,1,2): "))
        if board[row][col]==" ":
            board[row][col]=player
            if check_win(board,player):
                print_board(board)
                print(f"Player {player} wins!")
                break
            if check_draw(board):
                print_board(board)
                print("It's a draw!")
                break
            player= "O" if player=="X" else "X"
        else:
            print("Cell already occupied. Try again.")

play_game()