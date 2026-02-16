from game_state_handler.game_state import GameState
from player_factory.player import Player
from game_state_handler.concerte_state.x_turn_state import XTurnState


class GameContext:

    def __init__(self):
        self.current_state: GameState = XTurnState()

    def set_state(self,state):
        self.current_state=state

    def get_current_state(self):
        return self.current_state

    def next_move(self,player:Player,is_own:bool):
        self.current_state.next(self,player,is_own)

    def is_game_over(self) -> bool:
        return self.current_state.is_game_over()


