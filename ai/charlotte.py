import chess;
import random;

from evaluation_engine import adina;

from . import ai_base;

class Intelligence(ai_base.IntelligenceBase):
    def generate_move(self, b: chess.Board) -> chess.Move:
        moves: dict[chess.Move, float] = {};

        move_list: list[chess.Move] = list(b.legal_moves);
        move_list.sort(
            key=lambda m: adina.move_heuristic(b, m),
            reverse=True);

        for move in move_list:
            b.push(move);
            score = self.minimax_eval(
                b,
                self.depth - 1,
                float("-inf"),
                float("inf"),
                maximizing=(b.turn == chess.WHITE),
            );
            b.pop();
            moves[move] = score;

        best_score = (
            max(moves.values())
            if self.color == chess.WHITE
            else min(moves.values())
        );

        best_moves = [m for m in moves if moves[m] == best_score];
        print("FINISH");
        return random.choice(best_moves);


    def minimax_eval(self, b: chess.Board, depth: int,
        alpha: float, beta: float,
        maximizing: bool) -> float:
        if depth == 0 or b.is_game_over():
            return adina.evaluate(b);

        if maximizing:
            maxscore = float("-inf");
            for move in b.legal_moves:
                b.push(move);
                score = self.minimax_eval(
                    b,
                    depth - 1,
                    alpha, beta,
                    False
                );
                b.pop();

                maxscore = max(maxscore, score);
                alpha = max(alpha, score);
                if alpha >= beta:
                    break;
            return maxscore;
        else:
            minscore = float("inf");
            for move in b.legal_moves:
                b.push(move);
                score = self.minimax_eval(
                    b,
                    depth - 1,
                    alpha, beta,
                    True
                );
                b.pop();

                minscore = min(minscore, score);
                beta = min(beta, score);
                if beta <= alpha:
                    break;
            return minscore;

