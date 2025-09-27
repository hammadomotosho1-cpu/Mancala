"""
mancala.py
Hammad Omotosho
04/04/2025
Section 30
hammado1@umbc.edu
Mancala game consisting of two playerw
"""

BLOCK_WIDTH = 6
BLOCK_HEIGHT = 5
BLOCK_SEP = "*"
SPACE = ' '


def draw_board(top_cups, bottom_cups, mancala_a, mancala_b):
    """
    draw_board is the function that you should call in order to draw the board.
        top_cups and bottom_cups are lists of strings.  Each string should be length BLOCK_WIDTH and each list should be of length BLOCK_HEIGHT.
        mancala_a and mancala_b should be 2d lists of strings.  Each string should be BLOCK_WIDTH in length, and each list should be 2 * BLOCK_HEIGHT + 1
    :param top_cups: This should be a list of strings that represents cups 1 to 6 (Each list should be at least BLOCK_HEIGHT in length, since each string in the list is a line.)
    :param bottom_cups: This should be a list of strings that represents cups 8 to 13 (Each list should be at least BLOCK_HEIGHT in length, since each string in the list is a line.)
    :param mancala_a: This should be a list of 2 * BLOCK_HEIGHT + 1 in length which represents the mancala at position 7.
    :param mancala_b: This should be a list of 2 * BLOCK_HEIGHT + 1 in length which represents the mancala at position 0.
    """
    board = [[SPACE for _ in range((BLOCK_WIDTH + 1) * (len(top_cups) + 2) + 1)] for _ in range(BLOCK_HEIGHT * 2 + 3)]
    for p in range(len(board)):
        board[p][0] = BLOCK_SEP
        board[p][len(board[0]) - 1] = BLOCK_SEP

    for q in range(len(board[0])):
        board[0][q] = BLOCK_SEP
        board[len(board) - 1][q] = BLOCK_SEP

    # draw midline
    for p in range(BLOCK_WIDTH + 1, (BLOCK_WIDTH + 1) * (len(top_cups) + 1) + 1):
        board[BLOCK_HEIGHT + 1][p] = BLOCK_SEP

    for i in range(len(top_cups)):
        for p in range(len(board)):
            board[p][(1 + i) * (1 + BLOCK_WIDTH)] = BLOCK_SEP

    for p in range(len(board)):
        board[p][1 + BLOCK_WIDTH] = BLOCK_SEP
        board[p][len(board[0]) - BLOCK_WIDTH - 2] = BLOCK_SEP

    for i in range(len(top_cups)):
        draw_block(board, i, 0, top_cups[i])
        draw_block(board, i, 1, bottom_cups[i])

    draw_mancala(0, mancala_a, board)
    draw_mancala(1, mancala_b, board)

    print('\n'.join([''.join(board[i]) for i in range(len(board))]))


def draw_mancala(fore_or_aft, mancala_string, the_board):
    """
        Draw_mancala is a helper function for the draw_board function.
    :param fore_or_aft: front or back (0, or 1)
    :param mancala_data: a list of strings of length 2 * BLOCK_HEIGHT + 1 each string of length BLOCK_WIDTH
    :param the_board: a 2d-list of characters which we are creating to print the board.
    """
    #mancala_string.replace('\n', ' ' * BLOCK_WIDTH)
    mancala_string = replace_newlines(mancala_string)
    mancala_data = [mancala_string[k * BLOCK_WIDTH: (k + 1) * BLOCK_WIDTH] for k in range(2 * BLOCK_HEIGHT + 1)]
    
    if fore_or_aft == 0:
        for i in range(len(mancala_data)):
            data = mancala_data[i][0: BLOCK_WIDTH].rjust(BLOCK_WIDTH)
            for j in range(len(mancala_data[0])):
                the_board[1 + i][1 + j] = data[j]
    else:
        for i in range(len(mancala_data)):
            data = mancala_data[i][0: BLOCK_WIDTH].rjust(BLOCK_WIDTH)
            for j in range(len(mancala_data[0])):
                the_board[1 + i][len(the_board[0]) - BLOCK_WIDTH - 1 + j] = data[j]


def draw_block(the_board, pos_x, pos_y, block_string):
    """
        Draw block is a helper function for the draw_board function.
    :param the_board: the board is the 2d grid of characters we're filling in
    :param pos_x: which cup it is
    :param pos_y: upper or lower
    :param block_data: the list of strings to put into the block.
    """
    #block_string = block_string.replace('\n', ' ' * BLOCK_WIDTH)
    block_string = replace_newlines(block_string)
    block_data = [block_string[k * BLOCK_WIDTH: (k + 1) * BLOCK_WIDTH] for k in range(BLOCK_HEIGHT)]
    
    for i in range(BLOCK_HEIGHT):
        data = block_data[i][0:BLOCK_WIDTH].rjust(BLOCK_WIDTH)
        for j in range(BLOCK_WIDTH):
            the_board[1 + pos_y * (BLOCK_HEIGHT + 1) + i][1 + (pos_x + 1) * (BLOCK_WIDTH + 1) + j] = data[j]

def replace_newlines(block_string):
    new_string = ''
    for i, c in enumerate(block_string):
        if c == '\n':
            if i % BLOCK_WIDTH == 0:
                new_string += ' ' * BLOCK_WIDTH
            else:
                print(BLOCK_WIDTH, i % BLOCK_WIDTH)
                new_string += ' ' * (BLOCK_WIDTH - (len(new_string) % BLOCK_WIDTH))
        else:
            new_string += c
    return new_string
def get_player(player_num):
    """ask for and return the player's name."""
    return input(f"Please enter the name for Player {player_num}: ")

def render_board(cups, player1_name, player2_name):
    """Displays the Mancala game board"""
    print("**************************************************")
    print("* *Cup* *Cup* *Cup* *Cup* *Cup* *Cup* *")
    print("* * 1 * * 2 * * 3 * * 4 * * 5 * * 6 * *")  
    print("* *Stones*Stones*Stones*Stones*Stones*Stones*")  
    print(f"*{player2_name:<6}* {cups[1]:>2} * {cups[2]:>2} * {cups[3]:>2} * {cups[4]:>2} * {cups[5]:>2} * {cups[6]:>2} *{player1_name:>6}*") 
    print("* * * * * * * * *") 
    print("* ***************************************** *") 
    print("* *Cup* *Cup* *Cup* *Cup* *Cup* *Cup* *")
    print("* * 13* * 12* * 11* * 10* * 9 * * 8 * *") 
    print(f"*Stones* {cups[13]:>2} * {cups[12]:>2} * {cups[11]:>2} * {cups[10]:>2} * {cups[9]:>2} * {cups[8]:>2} *Stones*") 
    print(f"* {cups[0]:>2} * * {cups[7]:>2} *") 
    print("* * * * * * * * *") 
    print("**************************************************")

def is_valid_number(s):
    """Verifies if the input string gives  a valid integer."""
    if not s:
        return False
    if s[0] == '-':
        if len(s) == 1:
            return False
        s = s[1:]
    return all('0' <= char <= '9' for char in s)

def take_turn(player, player_name, cups):
    """Handles a player's turn, including validation and cup distribution."""
    mancala_index = 7 if player == 1 else 0
    opponent_mancala = 0 if player == 1 else 7

    move_valid = False
    move = -1
    while not move_valid:
        move_input = input(f"{player_name}, which cup would you like to pick from? (1-6 or 8-13) ")
        if is_valid_number(move_input):
            current_move = int(move_input)

            # Allow moves from both ranges (1-6 or 8-13)
            if 1 <= current_move <= 6 or 8 <= current_move <= 13:
                if cups[current_move] > 0:
                    move = current_move
                    move_valid = True
                else:
                    print("This cup is empty. Choose another one.")
            else:
                print(f"Invalid cup number. Please choose between 1-6 or 8-13.")
        else:
            print("Invalid input. Please enter a valid number.")

    stones = cups[move]
    cups[move] = 0
    print(f"{player_name} selects cup {move} and takes {stones} stones.")

    index = move
    while stones > 0:
        index = (index + 1) % 14
        cups[index] += 1
        stones -= 1

    if index == 0 or index == 7:
        print("The last stone landed in a Mancala.")
        print("You get another turn.")
        return True

    return False

def is_game_complete(cups):
    """Checks if the game has ended (when one side's cups are empty)."""
    player1_empty = all(cups[i] == 0 for i in range(1, 7))
    player2_empty = all(cups[i] == 0 for i in range(8, 14))

    return player1_empty or player2_empty

def run_game():
    """runs the Mancala game."""
    
    cups = [0] * 14
    for i in range(1, 7): cups[i] = 4
    for i in range(8, 14): cups[i] = 4

    
    player1 = get_player(1)
    player2 = get_player(2)

    turn = 1
    game_active = True

    while game_active:
        if is_game_complete(cups):
            game_active = False
        else:
            # shows how the board currently looks
            render_board(cups, player1, player2)

            # Checks  whose turn it is and let them take their move
            current_player_name = player1 if turn == 1 else player2
            continue_turn = take_turn(turn, current_player_name, cups)

            if not continue_turn:
                turn = 2 if turn == 1 else 1

   
    print("\n:):)BOARD DONE:):)=")
    render_board(cups, player1, player2)

    p1_score = cups[7]
    p2_score = cups[0]
    print(f"Final Score: {player1} (P1) = {p1_score}, {player2} (P2) = {p2_score}")
    if p1_score > p2_score:
        print(f"{player1} is the winner!")
    elif p2_score > p1_score:
        print(f"{player2} is the winner!")
    else:
        print("It's a tie!")


if __name__ == "__main__":
    run_game()
   
