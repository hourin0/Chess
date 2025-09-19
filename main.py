import random
import sys;

import chess;

from ai import *;

from cvc import com_vs_com;
from pvc import player_vs_com;

# Configure AI shits here.
white = charlotte.Intelligence(
    chess.WHITE,
    random.choice(openings.WHITE_OPENING),
    4
);

black = llambda.Intelligence(chess.BLACK,depth=4,time_limit_ms=1000);

cvc: bool = True;
board: chess.Board = chess.Board();
if len(sys.argv) == 2:
    if sys.argv[1] == "cvc":
        cvc = True;
    else:
        board = chess.Board(sys.argv[1])
elif len(sys.argv) == 3:
    cvc = sys.argv[1] == "cvc";
    board = chess.Board(sys.argv[2]);

if __name__ == "__main__":
    if not cvc:
        player_vs_com(board, black);
    else:
        com_vs_com(board, white, black);
    print("gugugaga");

