from game_state_handler.game_state import GameState
from player_factory.player import Player


class BTurnState(GameState):
    def next(self, context, player: Player, is_own: bool):
        from game_state_handler.concerte_state.x_turn_state import XTurnState
        if is_own:
            self.set_win_state(context,player)
        else:
            context.set_state(XTurnState())

    def is_game_over(self):
        return False
