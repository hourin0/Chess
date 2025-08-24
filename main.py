import chess;
import chess.svg;

board: chess.Board = chess.Board();
should_end: bool = False;

while not should_end:
    print(board);

    svg = chess.svg.board(board, size=350);
    with open("board.svg", "w") as f:
        f.write(svg);

    user: str = input();
    if user == "help":
        print(board.legal_moves);
        continue;

    try:
        board.push_san(user);
    except:
        print("Invalid move!");
        pass;

    should_end = board.is_checkmate() or board.is_stalemate();

