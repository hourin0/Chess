import chess;

PIECE_VALUES = {
    chess.PAWN: 1,
    chess.KNIGHT: 3.2,
    chess.BISHOP: 3.4,
    chess.ROOK: 5,
    chess.QUEEN: 9,
    chess.KING: 0
};

def evaluate(b: chess.Board) -> float:
    material = material_point(b);
    # mobility = mobility_point(b, color) * 0.05;
    mobility = 0;
    pawn_score = evaluate_pawns(b);

    return material + mobility + pawn_score;

def game_ends_with_draw(b: chess.Board) -> bool:
    return b.is_stalemate() or b.can_claim_draw();

def terminal_condition(b: chess.Board, depth=0) -> float | None:
    if b.is_checkmate():
        return 100000-depth if b.turn == chess.BLACK else -100000+depth;
    elif game_ends_with_draw(b):
        # TODO: adjust score based on side's advantage.
        return 0;
    return None;

def evaluate_pawns(b: chess.Board) -> float:
    doubled = doubled_pawns(b, chess.WHITE) - \
        doubled_pawns(b, chess.BLACK);
    return -0.5*doubled;

def doubled_pawns(b: chess.Board, color: chess.Color) -> int:
    count: int = 0;
    pawn: chess.Piece = chess.Piece(chess.PAWN, color);
    for file in chess.FILE_NAMES:
        filen = ord(file) - ord("a");
        squares = [sq for sq in chess.SQUARES \
                if chess.square_file(sq) == filen];
        file_pawns = sum(1 for sq in squares if b.piece_at(sq) == pawn);
        if file_pawns > 1:
            count += file_pawns - 1;
    return count;

def material_point(b: chess.Board) -> float:
    point: float = 0;

    for piece in PIECE_VALUES:
        point += len(b.pieces(piece, chess.WHITE)) * PIECE_VALUES[piece];
        point -= len(b.pieces(piece, chess.BLACK)) * PIECE_VALUES[piece];

    return point;

def mobility_point(b: chess.Board, color: chess.Color) -> float:
    point: float = b.legal_moves.count();
    if color == chess.WHITE:
        return point;
    return -point;

def move_heuristic(b: chess.Board, m: chess.Move) -> float:
    capture = capture_score(b, m);
    check = 5 if b.gives_check(m) else 0;
    return capture + check;

def capture_score(b: chess.Board, m: chess.Move) -> float:
    if b.is_capture(m):
        v = b.piece_at(m.to_square);
        if b.is_en_passant(m):
            v = chess.Piece(chess.PAWN, not b.turn);
        a = b.piece_at(m.from_square);
        if v is not None and a is not None:
            return PIECE_VALUES[v.piece_type] - PIECE_VALUES[a.piece_type];
    return 0;

