from game_state_handler.context.game_context import GameContext
from game_state_handler.game_state import GameState
from player_factory.player import Player


class OWinState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return True
