import time;
import random;

import chess;

from evaluation_engine import adina;

from . import ai_base;

class Intelligence(ai_base.IntelligenceBase):
    def __init__(self, color: chess.Color,
        opening: list[str] | None = None,
        depth=0, time=1.0) -> None:
        self.opening: list[str] | None = opening;
        self.opening_index = 0;

        self.timelim: float = time;
        super().__init__(color, depth);

    def generate_move(self, b: chess.Board) -> chess.Move:
        if self.opening is not None and \
            self.opening_index < len(self.opening):
            move = b.parse_san(self.opening[self.opening_index]);
            print(f"Book move: {move}");
            self.opening_index += 1;
            return move;

        best_move = None;
        best_score = float("-inf") if b.turn == self.color else float("inf");
        self._start_timer();

        for depth in range(1, self.depth+1):
            if self._check_time():
                break;

            alpha, beta = float("-inf"), float("inf");
            score, move = self.minimax_eval(
                b,
                depth,
                alpha, beta,
                b.turn == self.color
            );

            print(f"{move} {score}");

            if self._timeout:
                break;

            if move is not None:
                best_move, best_score = move, score;
            if abs(best_score) >= 99000:
                break;

        print(f"{best_move} IS CHOSEN");
        return best_move or random.choice(list(b.legal_moves));

    def minimax_eval(self, b: chess.Board, depth: int,
        alpha: float, beta: float,
        maximizing: bool) -> tuple[float, chess.Move | None]:
        if self._check_time():
            return self.evaluate(b), None;

        terminal = adina.terminal_condition(b);
        if terminal is not None:
            return terminal, None;
        if depth == 0:
            return self.evaluate(b), None;

        best_move: chess.Move | None = None;
        moves = self.ordered_moves(b);

        if maximizing:
            best = float("-inf");
            for move in moves:
                b.push(move);
                child_val, _ = self.minimax_eval(
                    b,
                    depth-1,
                    alpha, beta,
                    not maximizing
                );
                b.pop();

                if self._timeout:
                    return best, best_move;
                if child_val > best:
                    best, best_move = child_val, move;
                alpha = max(alpha, best);
                if alpha >= beta:
                    break;
            return best, best_move;

        else:
            best = float("inf");
            for move in moves:
                b.push(move);
                child_val, _ = self.minimax_eval(
                    b,
                    depth-1,
                    alpha, beta,
                    not maximizing
                );
                b.pop();

                if self._timeout:
                    return best, best_move;
                if child_val < best:
                    best, best_move = child_val, move;
                beta = min(beta, best);
                if alpha >= beta:
                    break;
            return best, best_move;

    def _start_timer(self):
        self._deadline = time.perf_counter() + self.timelim;
        self._timeout = False;

    def _check_time(self) -> bool:
        if time.perf_counter() >= self._deadline:
            self._timeout = True;
        return self._timeout;

