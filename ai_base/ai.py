from abc import ABC, abstractmethod;
import chess;

class IntelligenceBase(ABC):
    @abstractmethod
    def generate_move(self, b: chess.Board) -> chess.Move:
        pass;

    @staticmethod
    def material_point(b: chess.Board) -> int:
        point: int = 0;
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

