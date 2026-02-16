from game_state_handler.game_state import GameState
from player_factory.player import Player


class AWinState(GameState):
    def next(self, context, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return True
