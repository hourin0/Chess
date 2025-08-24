import chess;
import random;

class Intelligence:
    def generate_move(self, b: chess.Board) -> chess.Move:
        legal_moves: list[chess.Move] = list(b.legal_moves);
        return random.choice(legal_moves);

