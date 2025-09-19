import chess
import random
import time
import math
import random

from evaluation_engine import adina;

from . import ai_base


class Intelligence(ai_base.IntelligenceBase):
    """A simple but stronger AI using depth-limited alpha-beta search.

    - Depth > 0: alpha-beta search maximizing self.color's evaluation.
    - Depth <= 0: falls back to 1-ply evaluation with random tie-break.
    """

    def __init__(self, color: chess.Color, depth: int = 1000,time_limit_ms: int = 10000) -> None:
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
        if (self._nodes % 256 == 0) and time.perf_counter() >= self._deadline:
            print(self._nodes)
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

            print(f"Alpha: {alpha} --- Beta: {beta} --- Value: {value} --- Move: {move} --- Depth: {d}")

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
        
        if board.is_fivefold_repetition() or board.is_seventyfive_moves() or board.is_insufficient_material():
            return 0
        return None
    
    def _mvvlva_score(self,board: chess.Board, m: chess.Move) -> int:
        if not board.is_capture(m):
            return 0
        
        victim = board.piece_at(m.to_square)
        attacker = board.piece_at(m.from_square)
        v = adina.PIECE_VALUES[victim.piece_type] if victim else 0
        a = adina.PIECE_VALUES[attacker.piece_type] if attacker else 0

        return v*100 -a

    def _ordered_moves(self, board: chess.Board,pv_hint : chess.Move | None) -> list[chess.Move]:
        """Basic move ordering: captures/checks first to improve pruning."""
        moves = list(board.legal_moves)

        def key(m: chess.Move) -> tuple:
            is_pv = 1 if (pv_hint is not None and m == pv_hint) else 0
            is_promo = 1 if m.promotion == chess.QUEEN else 0
            cap = 1 if board.is_capture(m) else 0
            ck = 1 if board.gives_check(m) else 0
            mvvlva = self._mvvlva_score(board=board,m=m)
            return (is_pv,is_promo,cap,ck,mvvlva)

        moves.sort(key=key,reverse=True)
        return moves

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
            # print(f"Evaluation: {self.evaluate(board)}")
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

