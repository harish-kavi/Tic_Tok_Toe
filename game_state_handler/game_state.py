from abc import ABC, abstractmethod
from common_enum.symbol import Symbol
from player_factory.player import Player


class GameState(ABC):
    @abstractmethod
    def next(self,context,player:Player,is_own:bool):
        pass

    @abstractmethod
    def is_game_over(self) -> bool:
        pass

    def set_win_state(self, context,player):
        from game_state_handler.concerte_state.a_win_state import AWinState
        from game_state_handler.concerte_state.o_win_state import OWinState
        from game_state_handler.concerte_state.x_win_state import XWinState
        if player.get_symbol() == Symbol.X:
            context.set_state(XWinState())
        elif player.get_symbol() == Symbol.O:
            context.set_state(OWinState())
        elif player.get_symbol() == Symbol.A:
            context.set_state(AWinState())
        elif player.get_symbol() == Symbol.B:
            self.set_win_state(context)
