import datetime;

import chess;
import chess.svg;
import chess.pgn;

from ai.ai_base import IntelligenceBase;

def com_vs_com(
    board: chess.Board,
    white: IntelligenceBase,
    black: IntelligenceBase):
    should_end: bool = False;

    while not should_end:
        
        side: chess.Color = board.turn;
        if side == chess.WHITE:
            print(10*"=" + "WHITE's TURN" + 10*"=")
            move = white.generate_move(board);
            board.push(move);
        else:
            print(10*"=" + "BLACK's TURN" + 10*"=")
            move = black.generate_move(board);
            board.push(move);
        # Change AFTER making a move
        svg = chess.svg.board(board, size=350);
        with open("board.svg", "w") as f:
            f.write(svg);
        should_end = board.is_game_over();

    pgn_state = chess.pgn.Game.from_board(board);
    now = datetime.datetime.now();
    export = now.__str__() + ".pgn";
    print(pgn_state, file=open(export, "w"), end="\n\n");
    print("Exported to ", export);

