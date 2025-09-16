import chess
import random
import time
import math
import random

from . import ai_base


class Intelligence(ai_base.IntelligenceBase):
    """A simple but stronger AI using depth-limited alpha-beta search.

    - Depth > 0: alpha-beta search maximizing self.color's evaluation.
    - Depth <= 0: falls back to 1-ply evaluation with random tie-break.
    """

    def __init__(self, color: chess.Color, depth: int = 1000,time_limit_ms: int = 1000) -> None:
        super().__init__(color, depth)
        self.time_limit_ms = time_limit_ms
        self._deadline = 0.0
        self._time_up = False
        self._nodes = 0
        self._prev_best_move = None
        self._prev_score = None

    def _start_timer(self):
        self._deadline =  time.perf_counter() + (self.time_limit_ms / 1000.0)
        self._time_up = False
        self._nodes = 0
    def _check_time(self):
        if time.perf_counter() >= self._deadline:
            self._time_up = True

    def generate_move(self, b: chess.Board) -> chess.Move:
        # Fallback: keep the previous 1-ply behavior if depth <= 0
        if self.depth <= 0:
            best_score = -float("inf")
            best_moves = []
            for move in b.legal_moves:
                b.push(move)
                score = self.evaluate(b)
                b.pop()
                if score > best_score:
                    best_score = score
                    best_moves = [move]
                elif score == best_score:
                    best_moves.append(move)
            return random.choice(best_moves)

        self._start_timer()
        best_move = None
        best_value = -float("inf") if b.turn == self.color else float("inf")

        max_try_depth = max(1,self.depth)
        for d in range(1,max_try_depth+1):
            self._check_time()
            if self._time_up:
                break
            alpha,beta = -float("inf"),float("inf")

            if self._prev_score is not None:
                w = 75
                alpha,beta = self._prev_score - w,self._prev_score+w
            value,move = self._alphabeta(b,d,alpha=alpha,beta=beta,pv_hint=self._prev_best_move)
            if (self._prev_score is not None) and (value <= alpha or value >= beta) and not self._time_up:
                value, move = self._alphabeta(b, d, -float("inf"), float("inf"), pv_hint=self._prev_best_move)
            # print(f"Alpha: {alpha} --- Beta: {beta} --- Value: {value} --- Move: {move}")
            if self._time_up:
                break
            if move is not None:
                best_move,best_value = move,value
                self._prev_best_move = move
                self._prev_score = value
            if abs(best_value) >= 10000:
                break
        # Alpha-beta search
        # Safety: if something went wrong, choose a legal move
        return best_move or random.choice(list(b.legal_moves))

    # --- Internals -------------------------------------------------------
    def _terminal_score(self, board: chess.Board) -> int | None:
        """Return a large win/loss/neutral score from self.color's view if game over, else None."""
        if board.is_checkmate():
            # Side to move is checkmated
            return -100000 if board.turn == self.color else 100000
        if board.is_stalemate() or board.is_insufficient_material() or board.can_claim_draw():
            return 0
        return None

    def _ordered_moves(self, board: chess.Board,pv_hint : chess.Move | None) -> list[chess.Move]:
        """Basic move ordering: captures/checks first to improve pruning."""
        moves = list(board.legal_moves)
        if pv_hint is not None and pv_hint in moves:
            moves.remove(pv_hint)
            moves.insert(0,pv_hint)

        def key(m: chess.Move):
            return (
                1 if board.is_capture(m) else 0,
                1 if board.gives_check(m) else 0,
            )
        tail = sorted(moves[1:],key=key,reverse=True) if len(moves) > 1 else []
        return [moves[0]] + tail if moves else tail

    def _alphabeta(self, board: chess.Board, depth: int, alpha: float, beta: float,pv_hint=None) -> tuple[float, chess.Move | None]:
        # Terminal and depth cutoff
        self._check_time()
        if self._time_up:
            return float(self.evaluate(board)),None
        self._nodes += 1

        terminal = self._terminal_score(board)
        if terminal is not None:
            return float(terminal), None
        if depth == 0:
            return float(self.evaluate(board)), None

        best_move: chess.Move | None = None
        moves = self._ordered_moves(board,pv_hint=pv_hint)
        # Max when it's our turn, Min when it's opponent's turn
        maximizing = (board.turn == self.color)
        if maximizing:
            value = -float("inf")
            for move in moves:
                board.push(move)
                child_value, _ = self._alphabeta(board, depth - 1, alpha, beta)
                board.pop()
                if self._time_up:
                    return value,best_move
                if child_value > value:
                    value, best_move = child_value, move
                alpha = max(alpha, value)
                if alpha >= beta:
                    break  # beta cut-off
            return value, best_move
        else:
            value = float("inf")
            for move in moves:
                board.push(move)
                child_value, _ = self._alphabeta(board, depth - 1, alpha, beta)
                board.pop()
                if self._time_up:
                    return value,best_move
                if child_value < value:
                    value, best_move = child_value, move
                beta = min(beta, value)
                if alpha >= beta:
                    break  # alpha cut-off
            return value, best_move

