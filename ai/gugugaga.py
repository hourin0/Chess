import chess;
import random;

from . import ai_base;

class Intelligence(ai_base.IntelligenceBase):
    def generate_move(self, b: chess.Board) -> chess.Move:
        legal_moves: list[chess.Move] = list(b.legal_moves);
        moves: dict[chess.Move, float] = {};

        for move in legal_moves:
            board: chess.Board = b.copy();
            board.push(move);
            moves[move] = self.evaluate(board);

        tmp: float = max(moves.values());
        probably_good_moves: list[chess.Move] = \
            [key for key in moves if moves[key] == tmp];
        # print(probably_good_moves);

        return random.choice(probably_good_moves);

