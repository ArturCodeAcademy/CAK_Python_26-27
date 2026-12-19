import os

cells = [" "] * 9
is_player_1_turn = True
is_game_over = False
winner = ""

colors = ["\033[91m", "\033[92m", "\033[94m", "\033[93m", "\033[95m", "\033[96m", "\033[90m", "\033[97m", "\033[98m", "\033[99m"]
boards =\
[
"""
 {0} | {1} | {2}
-----------
 {3} | {4} | {5}
-----------
 {6} | {7} | {8} 
 
""",
"""
 {0} | {1} | {2}
---+---+---
 {3} | {4} | {5}
---+---+---
 {6} | {7} | {8} 
""",
"""
{0}{1}{2}
{3}{4}{5}
{6}{7}{8}
"""
]

os.system('cls' if os.name == 'nt' else 'clear')

for i, board in enumerate(boards):
    print(f"Board {i + 1}:")
    print(board.format(*[str(j + 1) for j in range(9)]))

board_index = int(input(f"Select a board (1 or {len(boards)}): ")) - 1
while board_index < 0 or board_index >= len(boards):
    board_index = int(input(f"Select a valid board (1 or {len(boards)}): ")) - 1


os.system('cls' if os.name == 'nt' else 'clear')

player_1 = input("Enter Player 1's character: ")
while len(player_1) != 1 or player_1 == " ":
    player_1 = input("Enter a valid (one non-space character) character for Player 1: ")

print("Select a color (1 - 10) for Player 1:")
print("1. \033[91mRed\033[0m")
print("2. \033[92mGreen\033[0m")
print("3. \033[94mBlue\033[0m")
print("4. \033[93mYellow\033[0m")
print("5. \033[95mMagenta\033[0m")
print("6. \033[96mCyan\033[0m")
print("7. \033[90mGray\033[0m")
print("8. \033[97mWhite\033[0m")
print("9. \033[98mBlack\033[0m")
print("10. \033[99mOrange\033[0m")
player_1_color_choice = int(input("Enter the number corresponding to your color choice: "))
while player_1_color_choice > 10 or player_1_color_choice < 1:
    player_1_color_choice = int(input("Enter a valid color choice (1 - 10): "))

player_1_color = f"{colors[player_1_color_choice - 1]}{player_1}\033[0m"

os.system('cls' if os.name == 'nt' else 'clear')

player_2 = input("Enter Player 2's character: ")
while len(player_2) != 1 or player_2 == " " or player_2 == player_1:
    player_2 = input("Enter a valid (one non-space character and different from Player 1) character for Player 2: ")

print("Select a color (1 - 10) for Player 1:")
print("1. \033[91mRed\033[0m")
print("2. \033[92mGreen\033[0m")
print("3. \033[94mBlue\033[0m")
print("4. \033[93mYellow\033[0m")
print("5. \033[95mMagenta\033[0m")
print("6. \033[96mCyan\033[0m")
print("7. \033[90mGray\033[0m")
print("8. \033[97mWhite\033[0m")
print("9. \033[98mBlack\033[0m")
print("10. \033[99mOrange\033[0m")
player_2_color_choice = int(input("Enter the number corresponding to your color choice: "))
while player_2_color_choice > 10 or player_2_color_choice < 1:
    player_2_color_choice = int(input("Enter a valid color choice (1 - 10): "))

player_2_color = f"{colors[player_2_color_choice - 1]}{player_2}\033[0m"

os.system('cls' if os.name == 'nt' else 'clear')

while not is_game_over:
    # Notify about the current player's turn
    if is_player_1_turn:
        print(f"Player 1's turn ({player_1_color})")
    else:
        print(f"Player 2's turn ({player_2_color})")

    # Display the current state of the board
    print(boards[board_index].format(*cells).replace(player_1, player_1_color).replace(player_2, player_2_color))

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
print(boards[board_index].format(*cells).replace(player_1, player_1_color).replace(player_2, player_2_color))

if winner != "":
    if winner == player_1:
        print(f"Player 1 ({player_1_color}) wins!")
    else:
        print(f"Player 2 ({player_2_color}) wins!")
else:
    print("The game is a draw!")