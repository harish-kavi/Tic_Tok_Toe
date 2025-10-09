from abc import ABC,abstractmethod
from board import Board
from position import Position

@abstractmethod
class PlayerStatery(ABC):
    def make_move(self, board: Board) -> Position:
        pass
