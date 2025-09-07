import sys;

import chess

import gugugaga;
from pvc import player_vs_com;

# Configure AI shits here.
ai = gugugaga.ai.Intelligence(chess.BLACK);

com_vs_com: bool = False;
board: chess.Board = chess.Board();
if len(sys.argv) == 2:
    if sys.argv[1] == "cvc":
        com_vs_com = True;
    else:
        board = chess.Board(sys.argv[1])
elif len(sys.argv) == 3:
    com_vs_com = sys.argv[1] == "cvc";
    board = chess.Board(sys.argv[2]);

if __name__ == "__main__":
    if not com_vs_com:
        player_vs_com(board, ai);
    print("gugugaga");

