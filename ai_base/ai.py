from abc import ABC, abstractmethod;
import chess;

class IntelligenceBase(ABC):
    def __init__(self, color: chess.Color, depth=0) -> None:
        self.color: chess.Color = color;
        self.depth: int = depth;

    @abstractmethod
    def generate_move(self, b: chess.Board) -> chess.Move:
        pass;

    @staticmethod
    def color2side(color: chess.Color) -> int:
        if color == chess.WHITE:
            return 1;
        return -1;

    def evaluate(self, b: chess.Board) -> float:
        material = self.material_point(b);
        mobility = self.mobility_point(b) * 0.05;
        blocked_pawns = 0.5 * (
            self.blocked_pawns(b, chess.WHITE) - \
            self.blocked_pawns(b, chess.BLACK));
        return (material + mobility - blocked_pawns) * \
            self.color2side(self.color);

    @staticmethod
    def blocked_pawns(b: chess.Board, color: chess.Color) -> int:
        count: int = 0;
        pawn = chess.Piece(chess.PAWN, color);
        for file in chess.FILE_NAMES:
            filen = ord(file) - ord("a");
            squares = [sq for sq in chess.SQUARES \
                    if chess.square_file(sq) == filen];
            file_pawns = sum(1 for sq in squares if b.piece_at(sq) == pawn);
            if file_pawns > 1:
                count += file_pawns - 1;
        return count;

    @staticmethod
    def mobility_point(b: chess.Board) -> float:
        point: float = b.legal_moves.count();
        return point;

    @staticmethod
    def material_point(b: chess.Board) -> float:
        point: float = 0;
        values = {
            chess.PAWN: 1,
            chess.KNIGHT: 3,
            chess.BISHOP: 3,
            chess.ROOK: 5,
            chess.QUEEN: 9,
            chess.KING: 0
        };

        for piece in values:
            point += len(b.pieces(piece, chess.WHITE)) * values[piece];
            point -= len(b.pieces(piece, chess.BLACK)) * values[piece];

        return point;

