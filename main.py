import chess;
import chess.svg;

import gugugaga;

board: chess.Board = chess.Board();
should_end: bool = False;
ai: gugugaga.ai.Intelligence = \
    gugugaga.ai.Intelligence(chess.BLACK);

while not should_end:
    print(board);
    print(ai.material_point(board));

    svg = chess.svg.board(board, size=350);
    with open("board.svg", "w") as f:
        f.write(svg);

    # Player part
    user: str = input();
    if user == "help":
        print(board.legal_moves);
        continue;
    try:
        board.push_san(user);
    except:
        print("Invalid move!");
        continue;

    # Com part
    board.push(ai.generate_move(board));

    should_end = board.is_checkmate() or board.is_stalemate();

