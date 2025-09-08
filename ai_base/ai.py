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
        return (material + mobility) * self.color2side(self.color);

    def mobility_point(self, b: chess.Board) -> float:
        point: float = b.legal_moves.count();
        return point;

    def material_point(self, b: chess.Board) -> float:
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

