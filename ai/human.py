import chess

from evaluation_engine import adina;
from . import ai_base;

class Intelligence(ai_base.IntelligenceBase):
    def __init__(self, color: chess.Color, depth=0) -> None:
        self._done = False;
        super().__init__(color, depth)

    def generate_move(self, b: chess.Board) -> chess.Move:
        print(b);
        move: chess.Move = chess.Move.null();

        while not self._done:
            user: str = input();
            match user:
                case "help":
                    print(b.legal_moves);

                case "eval":
                    print(adina.evaluate(b));

                case _:
                    try:
                        move = b.push_san(user);
                        b.pop();
                        self._done = False;
                        return move;
                    except:
                        print("invalid command/move");

        return move;

