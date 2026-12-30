def display_board(board):
    for i in range(3):
        for j in range(3):
            print(board[i][j], end = " ")
        print("")

def update_board(board, position, player_symbol):
	if position == 1:
		board[0][0] = player_symbol
	elif position == 2:
		board[0][1] = player_symbol
	elif position == 3:
		board[0][2] = player_symbol
	elif position == 4:
		board[1][0] = player_symbol
	elif position == 5:
		board[1][1] = player_symbol
	elif position == 6:
		board[1][2] = player_symbol
	elif position == 7:
		board[2][0] = player_symbol
	elif position == 8:
		board[2][1] = player_symbol
	elif position == 9:
		board[2][2] = player_symbol
	return board

def check_win(board, player_symbol):
	if board[0][0] == board[0][1] == board[0][2] == player_symbol:
		return True
	elif board[1][0] == board[1][1] == board[1][2] == player_symbol:
		return True
	elif board[2][0] == board[2][1] == board[2][2] == player_symbol:
		return True
	elif board[0][0] == board[1][0] == board[2][0] == player_symbol:
		return True
	elif board[0][1] == board[1][1] == board[2][1] == player_symbol:
		return True
	elif board[0][2] == board[1][2] == board[2][2] == player_symbol:
		return True
	elif board[0][0] == board[1][1] == board[2][2] == player_symbol:
		return True
	elif board[2][0] == board[1][1] == board[0][2] == player_symbol:
		return True
	else:
		return False


def poscheck(pos):
	if pos not in range(1, 10):
		print("Out of bounds. Try again!")
		pos = int(input("Enter a position."))
		return pos
	elif not isinstance(pos, int):
		print("Position already taken. Try again!")
		pos = int(input("Enter a position."))
		return pos
	else:
		return pos

board = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

def boardcheck(board):
    for i in range(3):
		for j in range(3):
			if board[i][k]

current_player = 0
playerXwin = False
playerOwin = False

print ("Welcome to Ramin's Tic-Tac-Toe!\nThe numbers 1-9 are positions.\nPlayer 1 is X, while player 2 is O.\n")
display_board(board)

while playerXwin == False and playerOwin == False:
    if current_player % 2 == 0:
        X = int(input("X, enter a position."))
        X = poscheck(X)
		update_board(board, X, "X")
		display_board(board)
		playerXwin = check_win(board, "X")
		if playerXwin:
            print("Player 1 (X) won!")
            break
	    else:
            current_player += 1
	else:


# WIP