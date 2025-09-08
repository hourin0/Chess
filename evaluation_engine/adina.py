import chess;

def evaluate(b: chess.Board, color: chess.Color) -> float:
    material = material_point(b);
    mobility = mobility_point(b, color) * 0.05;
    pawn_score = evaluate_pawns(b);

    return material + mobility + pawn_score;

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
    values = {
        chess.PAWN: 1,
        chess.KNIGHT: 3.2,
        chess.BISHOP: 3.4,
        chess.ROOK: 5,
        chess.QUEEN: 9,
        chess.KING: 0
    };

    for piece in values:
        point += len(b.pieces(piece, chess.WHITE)) * values[piece];
        point -= len(b.pieces(piece, chess.BLACK)) * values[piece];

    return point;

def mobility_point(b: chess.Board, color: chess.Color) -> float:
    point: float = b.legal_moves.count();
    if color == chess.WHITE:
        return point;
    return -point;

