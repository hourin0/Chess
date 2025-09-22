import random
import sys;

import chess;

from ai import *;

from cvc import com_vs_com;

# Configure AI shits here.
white = charlotte.Intelligence(
    chess.WHITE,
    random.choice(openings.WHITE_OPENING),
    16,
    5,
);

black = human.Intelligence(chess.BLACK);

board: chess.Board = chess.Board();
if len(sys.argv) == 2:
    board = chess.Board(sys.argv[1]);
    white.clear_opening();
    black.clear_opening();

if __name__ == "__main__":
    com_vs_com(board, white, black);
    print("gugugaga");

