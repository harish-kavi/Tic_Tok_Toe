from abc import ABC,abstractmethod
from utility.board import Board
from utility.position import Position

@abstractmethod
class PlayerStatery(ABC):
    def make_move(self, board: Board) -> Position:
        pass
