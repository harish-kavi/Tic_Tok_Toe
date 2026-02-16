from game_state_handler.game_state import GameState
from game_state_handler.concerte_state.o_turn_state import OTurnState
from player_factory.player import Player


class XTurnState(GameState):
    def next(self,context,player:Player,is_own:bool):
        if is_own:
            self.set_win_state(context,player)
        else:
            context.set_state(OTurnState())

    def is_game_over(self) -> bool:
        return  False
