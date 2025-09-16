import chess;
import random;

from evaluation_engine import adina;

from . import ai_base;

class Intelligence(ai_base.IntelligenceBase):
    def generate_move(self, b: chess.Board) -> chess.Move:
        moves: dict[chess.Move, float] = {};

        for move in b.legal_moves:
            b.push(move);
            score = self.negamax_eval(b, self.depth);
            b.pop();
            moves[move] = score;

        best_score = max(moves.values());
        best_moves = [m for m in moves if moves[m] == best_score];
        return random.choice(best_moves);

    def negamax_eval(self, b: chess.Board, depth: int) -> float:
        if depth==0 or b.is_game_over():
            return self.evaluate(b);
        maxscore = float("-inf");
        for move in b.legal_moves:
            b.push(move);
            score = -self.negamax_eval(b, depth-1);
            maxscore = max(maxscore, score);
            b.pop();
        return maxscore;

