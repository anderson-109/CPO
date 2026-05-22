def print_board(board):
    print("\n")
    print(f" {board[0]} | {board[1]} | {board[2]}")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]}")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]}")
    print("\n")


def check_winner(board, player):
    win_patterns = [
        (0, 1, 2),
        (3, 4, 5),
        (6, 7, 8),
        (0, 3, 6),
        (1, 4, 7),
        (2, 5, 8),
        (0, 4, 8),
        (2, 4, 6),
    ]
    return any(board[a] == board[b] == board[c] == player for a, b, c in win_patterns)


def check_draw(board):
    return all(cell in ["X", "O"] for cell in board)


def get_move(board, player):
    while True:
        try:
            move = int(input(f"玩家 {player}，請輸入格子編號 (1-9): ")) - 1
            if move < 0 or move > 8:
                print("請輸入 1 到 9 的數字。")
                continue
            if board[move] in ["X", "O"]:
                print("這格已經被佔用，請選其他格。")
                continue
            return move
        except ValueError:
            print("輸入無效，請輸入數字。")


def play_game():
    board = [str(i) for i in range(1, 10)]
    current_player = "X"

    print("=== 井字遊戲 ===")
    print("輸入 1-9 來下棋：")
    print_board(board)

    while True:
        move = get_move(board, current_player)
        board[move] = current_player
        print_board(board)

        if check_winner(board, current_player):
            print(f"玩家 {current_player} 獲勝！")
            break

        if check_draw(board):
            print("平手！")
            break

        current_player = "O" if current_player == "X" else "X"


if __name__ == "__main__":
    play_game()
