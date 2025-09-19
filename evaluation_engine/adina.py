import chess;

import chess

# Giá trị quân (centipawn)
PIECE_VALUES = {
    chess.PAWN:   100,
    chess.KNIGHT: 320,
    chess.BISHOP: 340,
    chess.ROOK:   500,
    chess.QUEEN:  900,
    chess.KING:  20000  # king "material" lớn nhưng PST sẽ xử lý
}

KNIGHT_PST = [
    -50,-40,-30,-30,-30,-30,-40,-50,
    -40,-20, 0, 0, 0, 0,-20,-40,
    -30, 0,5,15,15,5, 0,-30,
    -30, 5,15,20,20,15, 5,-30,
    -30, 0,15,20,20,15, 0,-30,
    -30, 5,5,15,15,5, 5,-30,
    -40,-20, 0, 5, 5, 0,-20,-40,
    -50,-40,-30,-30,-30,-30,-40,-50
]
BISHOP_PST = [
    -20,-10,-10,-10,-10,-10,-10,-20,
    -10, 5, 0, 0, 0, 0, 5,-10,
    -10,10,10,10,10,10,10,-10,
    -10, 0,10,10,10,10, 0,-10,
    -10, 5, 5,10,10, 5, 5,-10,
    -10, 0, 5,10,10, 5, 0,-10,
    -10, 0, 0, 0, 0, 0, 0,-10,
    -20,-10,-10,-10,-10,-10,-10,-20
]
ROOK_PST = [
    0,0,0,0,0,0,0,0,
    5,10,10,10,10,10,10,5,
    -5,0,0,0,0,0,0,-5,
    -5,0,0,0,0,0,0,-5,
    -5,0,0,0,0,0,0,-5,
    -5,0,0,0,0,0,0,-5,
    -5,0,0,0,0,0,0,-5,
    0,0,0,5,5,0,0,0
]
QUEEN_PST = [
    -20,-10,-10,-5,-5,-10,-10,-20,
    -10,0,0,0,0,0,0,-10,
    -10,0,5,5,5,5,0,-10,
    -5,0,5,5,5,5,0,-5,
    0,0,5,5,5,5,0,-5,
    -10,5,5,5,5,5,0,-10,
    -10,0,5,0,0,0,0,-10,
    -20,-10,-10,-5,-5,-10,-10,-20
]
KING_PST_MG = [
    -30,-40,-40,-50,-50,-40,-40,-30,
    -30,-40,-40,-50,-50,-40,-40,-30,
    -30,-40,-40,-50,-50,-40,-40,-30,
    -30,-40,-40,-50,-50,-40,-40,-30,
    -20,-30,-30,-40,-40,-30,-30,-20,
    -10,-20,-20,-20,-20,-20,-20,-10,
    20,20,0,0,0,0,20,20,
    20,30,10,0,0,10,30,20
]
KING_PST_EG = [
    -50,-40,-30,-20,-20,-30,-40,-50,
    -30,-20,-10,0,0,-10,-20,-30,
    -30,-10,20,30,30,20,-10,-30,
    -30,-10,30,40,40,30,-10,-30,
    -30,-10,30,40,40,30,-10,-30,
    -30,-10,20,30,30,20,-10,-30,
    -30,-30,0,0,0,0,-30,-30,
    -50,-30,-30,-30,-30,-30,-30,-50
]

PST = {
    chess.KNIGHT: KNIGHT_PST,
    chess.BISHOP: BISHOP_PST,
    chess.ROOK:   ROOK_PST,
    chess.QUEEN:  QUEEN_PST,
}

CENTER_SQUARES = [chess.D4,chess.E4,chess.D5,chess.E5]
EXTENDED_CENTER = [chess.C3,chess.C4,chess.C5,chess.C6,
                   chess.F3,chess.F4,chess.F5,chess.F6]


def evaluate(b: chess.Board) -> float:
    material = material_point(b);
    # mobility = mobility_point(b, color) * 0.05;
    mobility = mobility_point(b)
    pawn_score = evaluate_pawns(b);
    king_safety_score = king_safety(b)
    phase = game_phase(b)
    pst = piece_square_score(b,phase)
    defended = defended_pieces_score(b)
    center = center_control_score(b)

    return material + \
        mobility + \
        pawn_score + \
        king_safety_score + \
        pst + \
        defended + \
        center;

def game_ends_with_draw(b: chess.Board) -> bool:
    return b.is_stalemate() or b.can_claim_draw() \
            or b.can_claim_threefold_repetition() \
            or b.is_fivefold_repetition() \
            or b.is_seventyfive_moves();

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

def is_passed_pawn(b: chess.Board, sq: int, color: chess.Color) -> bool:
    file = chess.square_file(sq)
    rank = chess.square_rank(sq)
    enemy = chess.BLACK if color == chess.WHITE else chess.WHITE
    enemy_pawns = b.pieces(chess.PAWN, enemy)
    for ep in enemy_pawns:
        ef = chess.square_file(ep)
        er = chess.square_rank(ep)
        if abs(ef - file) <= 1:
            if (color == chess.WHITE and er > rank) or (color == chess.BLACK and er < rank):
                return False
    return True

def defended_pieces_score(b: chess.Board) -> int:
    score = 0
    for color in [chess.WHITE,chess.BLACK]:
        pieces = [sq for sq in chess.SQUARES if (p:=b.piece_at(sq)) and p.color==color]
        for sq in pieces:
            # Being attacked??? gay
            if len(b.attackers(color, sq)) > 1:  # >1 vì bản thân nó không attack mình
                if color == chess.WHITE:
                    score += 5
                else:
                    score -= 5
    return score

def center_control_score(b: chess.Board) -> int:
    score = 0
    # 1. Pieces at center + extended center
    for sq in CENTER_SQUARES + EXTENDED_CENTER:
        p = b.piece_at(sq)
        if p is not None:
            if p.color == chess.WHITE:
                score += 15
            else:
                score -= 15

    # 2. Pieces attacking center + extended center
    for sq in CENTER_SQUARES + EXTENDED_CENTER:
        if b.is_attacked_by(chess.WHITE, sq):
            score += 5
        if b.is_attacked_by(chess.BLACK, sq):
            score -= 5
    return score



def king_safety(b: chess.Board) -> int:
    score = 0
    white_king = b.king(chess.WHITE)
    black_king = b.king(chess.BLACK)
    # phạt nếu ít pawn che chắn trước king
    if white_king is not None:
        rank = chess.square_rank(white_king)
        file = chess.square_file(white_king)
        # ví dụ kiểm tra 3 ô trước king
        for f in [file-1,file,file+1]:
            sq = chess.square(f, rank-1) if rank>0 and 0<=f<8 else None
            if sq is not None and b.piece_at(sq) != chess.Piece(chess.PAWN,chess.WHITE):
                score -= 10
    if black_king is not None:
        rank = chess.square_rank(black_king)
        file = chess.square_file(black_king)
        for f in [file-1,file,file+1]:
            sq = chess.square(f, rank+1) if rank<7 and 0<=f<8 else None
            if sq is not None and b.piece_at(sq) != chess.Piece(chess.PAWN,chess.BLACK):
                score += 10
    return score


def material_point(b: chess.Board) -> float:
    point: float = 0;

    for piece in PIECE_VALUES:
        point += len(b.pieces(piece, chess.WHITE)) * PIECE_VALUES[piece];
        point -= len(b.pieces(piece, chess.BLACK)) * PIECE_VALUES[piece];

    return point;

def game_phase(b: chess.Board) -> float:
    """0.0 = opening, 1.0 = endgame"""
    total_material = 0
    for pt in (chess.ROOK,chess.QUEEN,chess.KNIGHT,chess.BISHOP):
        total_material += len(b.pieces(pt,chess.WHITE))*PIECE_VALUES[pt]
        total_material += len(b.pieces(pt,chess.BLACK))*PIECE_VALUES[pt]
    # 6200 ~ material midgame
    phase = 1.0 - min(total_material/6200.0,1.0)
    return phase

def piece_square_score(b: chess.Board, phase: float) -> int:
    score = 0
    for color in [chess.WHITE, chess.BLACK]:
        for pt, table in PST.items():
            for sq in b.pieces(pt, color):
                # lật bảng cho Black
                index = sq if color == chess.WHITE else chess.square_mirror(sq)
                val = table[index]
                score += val if color == chess.WHITE else -val
        # King PST blend opening/endgame
        for sq in b.pieces(chess.KING, color):
            idx = sq if color == chess.WHITE else chess.square_mirror(sq)
            kmg = KING_PST_MG[idx]
            keg = KING_PST_EG[idx]
            king_val = int((1-phase)*kmg + phase*keg)
            score += king_val if color == chess.WHITE else -king_val
    return score

def mobility_point(b: chess.Board) -> int:
    saved_turn = b.turn
    b.turn = chess.WHITE
    white_moves = sum(1 for _ in b.legal_moves)
    b.turn = chess.BLACK
    black_moves = sum(1 for _ in b.legal_moves)
    b.turn = saved_turn
    return (white_moves - black_moves) * 5  # 5 centipawn mỗi nước chênh

def castling_multiplier() -> float:
    return 1500;

def move_heuristic(b: chess.Board, m: chess.Move) -> float:
    capture = capture_score(b, m);
    check = 2000 if b.gives_check(m) else 0;
    castling = castling_multiplier() if b.is_castling(m) else 0;
    return capture + check + castling;

def capture_score(b: chess.Board, m: chess.Move) -> float:
    if b.is_capture(m):
        v = b.piece_at(m.to_square);
        if b.is_en_passant(m):
            v = chess.Piece(chess.PAWN, not b.turn);
        a = b.piece_at(m.from_square);
        if v is not None and a is not None:
            return PIECE_VALUES[v.piece_type]*100 - PIECE_VALUES[a.piece_type];
    return 0;

