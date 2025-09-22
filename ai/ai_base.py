from abc import ABC, abstractmethod;
import chess

from evaluation_engine import adina;

class IntelligenceBase(ABC):
    def __init__(self, color: chess.Color, depth=0) -> None:
        self.color: chess.Color = color;
        self.depth: int = depth;
        self.opening: list[str] | None = None;
        self.opening_index: int = 0;

    def clear_opening(self):
        self.opening = None;

    def use_opening(self, o: list[str] | None):
        self.opening = o;
        self.opening_index = 0;

    @abstractmethod
    def generate_move(self, b: chess.Board) -> chess.Move:
        pass;

    @staticmethod
    def color2side(color: chess.Color) -> int:
        if color == chess.WHITE:
            return 1;
        return -1;

    def ordered_moves(self, b: chess.Board) -> list[chess.Move]:
        move_list: list[chess.Move] = list(b.legal_moves);
        move_list.sort(
            key=lambda m: adina.move_heuristic(b, m),
            reverse=True);
        return move_list;

    # Returns evaluation of current board respective to AI's color.
    # To evaluate other color, use adina.evaluate();
    def evaluate(self, b: chess.Board) -> float:
        return adina.evaluate(b) * self.color2side(self.color);

