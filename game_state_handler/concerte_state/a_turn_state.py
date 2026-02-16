from game_state_handler.game_state import GameState
from game_state_handler.concerte_state.b_turn_state import BTurnState
from player_factory.player import Player


class ATurnState(GameState):
    def next(self, context, player: Player, is_own: bool):
        if is_own:
          self.set_win_state(context, player)
        else:
            context.set_state(BTurnState())

    def is_game_over(self):
        return False
