import time;
import random;

import chess;

from evaluation_engine import adina;

from . import ai_base;

class Intelligence(ai_base.IntelligenceBase):
    def __init__(self, color: chess.Color, depth=0, time=1.0) -> None:
        self.time: float = time;
        super().__init__(color, depth);

    def generate_move(self, b: chess.Board) -> chess.Move:
        moves: dict[chess.Move, float] = {};
        self.start_time = time.time();

        for move in self.ordered_moves(b):
            if time.time() - self.start_time > self.time:
                break;

            b.push(move);
            score = self.minimax_eval(
                b,
                self.depth - 1,
                float("-inf"),
                float("inf"),
                maximizing=(b.turn == chess.WHITE),
            );
            b.pop();
            print("MOVE CONSIDERED");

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
        term = adina.terminal_condition(b);
        if term is not None:
            return term;

        if time.time() - self.start_time > self.time:
            return term if term is not None else adina.evaluate(b);

        if depth == 0:
            return adina.evaluate(b);

        if maximizing:
            maxscore = float("-inf");
            for move in self.ordered_moves(b):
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
            for move in self.ordered_moves(b):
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

