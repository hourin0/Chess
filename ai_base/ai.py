from abc import ABC, abstractmethod;
import chess

from evaluation_engine import adina;

class IntelligenceBase(ABC):
    def __init__(self, color: chess.Color, depth=0) -> None:
        self.color: chess.Color = color;
        self.depth: int = depth;

    @abstractmethod
    def generate_move(self, b: chess.Board) -> chess.Move:
        pass;

    @staticmethod
    def color2side(color: chess.Color) -> int:
        if color == chess.WHITE:
            return 1;
        return -1;

    # Returns evaluation of current board respective to AI's color.
    # To evaluate other color, use adina.evaluate();
    def evaluate(self, b: chess.Board) -> float:
        return adina.evaluate(b, self.color) * self.color2side(self.color);

