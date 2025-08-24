import chess;

board: chess.Board = chess.Board();
should_end: bool = False;

while not should_end:
    print(board);
    user: str = input();
    if user == "help":
        print(board.legal_moves);
        continue;
    board.push_san(user);
    should_end = board.is_checkmate() or board.is_stalemate();

