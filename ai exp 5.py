
board = [" " for i in range(9)]
def print_board():
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print("--+---+--")
def check_winner(player):
    win_positions = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for pos in win_positions:
        if board[pos[0]] == board[pos[1]] == board[pos[2]] == player:
            return True
    return False
def play_game():
    current_player = "X"
    for turn in range(9):
        print_board()
        position = int(input(f"player {current_player}, enter postion (1-9): ")) - 1
        if board[position] == " ":
            board[position] = current_player
        else:
            print("position already taken. try again.")
            continue
        if check_winner(current_player):
            print_board()
            print(f"player {current_player} wins!")
            return
        current_player = "O" if current_player == "X" else "X"
    print_board()
    print("It's a Draw!")
play_game()     
