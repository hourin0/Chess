# Player vs. com

import datetime;

import chess;
import chess.svg;
import chess.pgn;

from ai.ai_base import IntelligenceBase
from evaluation_engine import adina;

def player_vs_com(board: chess.Board, ai: IntelligenceBase):
    should_end: bool = False;

    while not should_end:
        print(board);
        print(adina.evaluate(board));

        svg = chess.svg.board(board, size=350);
        with open("board.svg", "w") as f:
            f.write(svg);

        # Player part
        user: str = input();
        skip_com: bool = True;
        match user:
            case "help":
                print(board.legal_moves);

            case "fen":
                print(board.fen());

            case "pgn":
                pgn_state = chess.pgn.Game.from_board(board);
                now = datetime.datetime.now();
                export = now.__str__() + ".pgn";
                print(pgn_state, file=open(export, "w"), end="\n\n");
                print("Exported to ", export);

            case _:
                skip_com = False;
                try:
                    board.push_san(user);
                except:
                    skip_com = True;
                    print("Invalid move!");

        should_end = board.is_checkmate() or board.is_stalemate();
        if should_end:
            break;

        # Com part
        if skip_com:
            continue;

        board.push(ai.generate_move(board));
        should_end = board.is_checkmate() or board.is_stalemate();

