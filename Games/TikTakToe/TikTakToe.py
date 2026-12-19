import os

cells = [" "] * 9

is_player_1_turn = True
is_game_over = False
winner = ""
player_1 = "X"
player_2 = "O"

while not is_game_over:
    # Notify about the current player's turn
    if is_player_1_turn:
        print(f"Player 1's turn ({player_1})")
    else:
        print(f"Player 2's turn ({player_2})")

    # Display the current state of the board
    print(f""" {cells[0]} | {cells[1]} | {cells[2]} 
-----------
 {cells[3]} | {cells[4]} | {cells[5]} 
-----------
 {cells[6]} | {cells[7]} | {cells[8]} """)

    # Prompt the current player to make a move
    row = int(input("Enter the row (1, 2, or 3): "))
    col = int(input("Enter the column (1, 2, or 3): "))

    # Check move validity
    if row < 1 or row > 3 or col < 1 or col > 3:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invalid move. Please try again.")
        continue
    index = (row - 1) * 3 + col - 1
    if cells[index] != " ":
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Invalid move. Please try again.")
        continue

    # Update the board
    if is_player_1_turn:
        cells[index] = player_1
    else:
        cells[index] = player_2

    # Check for a winner
    for i in range(3):
        if cells[0 + i * 3] == cells[1 + i * 3] == cells[2 + i * 3] != " ":
            winner = cells[0 + i * 3]
            is_game_over = True

        if cells[i] == cells[i + 3] == cells[i + 6] != " ":
            winner = cells[i]
            is_game_over = True

    if cells[0] == cells[4] == cells[8] != " ":
        winner = cells[0]
        is_game_over = True

    if cells[2] == cells[4] == cells[6] != " ":
        winner = cells[2]
        is_game_over = True

    # Check for a draw
    if " " not in cells:
        is_game_over = True

    is_player_1_turn = not is_player_1_turn
    os.system('cls' if os.name == 'nt' else 'clear')

# Notify about the game result (winner or draw)
print(f""" {cells[0]} | {cells[1]} | {cells[2]} 
-----------
 {cells[3]} | {cells[4]} | {cells[5]} 
-----------
 {cells[6]} | {cells[7]} | {cells[8]} """)

if winner != "":
    if winner == player_1:
        print(f"Player 1 ({player_1}) wins!")
    else:
        print(f"Player 2 ({player_2}) wins!")
else:
    print("The game is a draw!")