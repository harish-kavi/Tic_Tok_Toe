from game_state_handler.concerte_state.a_turn_state import ATurnState
from game_state_handler.game_state import GameState
from player_factory.player import Player


class OTurnState(GameState):
    def next(self, context, player: Player, is_own: bool):
        if is_own:
            self.set_win_state(context,player)
        else:
            context.set_state(ATurnState())

    def is_game_over(self):
        return False
