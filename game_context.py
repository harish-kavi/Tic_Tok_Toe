from player import Player
from abc import ABC,abstractmethod
from symbol import Symbol


class GameContext:

    def __init__(self):
        self.current_state:GameState=XTurnState()

    def set_state(self,state):
        self.current_state=state

    def get_current_state(self):
        return self.current_state

    def next_move(self,player:Player,is_own:bool):
        self.current_state.next(self,player,is_own)

    def is_game_over(self) -> bool:
        return self.current_state.is_game_over()


class GameState(ABC):
    @abstractmethod
    def next(self,context:GameContext,player:Player,is_own:bool):
        pass
    @abstractmethod
    def is_game_over(self) -> bool:
        pass


class XTurnState(GameState):
    def next(self,context:GameContext,player:Player,is_own:bool):
        if is_own:

            if player.get_symbol()==Symbol.X:
                context.set_state(XWinState())
            else:
                context.set_state(OWinState())
        else:
            context.set_state(OTurnState())

    def is_game_over(self) -> bool:
        return  False


class OTurnState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        if is_own:
            if player.get_symbol()==Symbol.O:
                context.set_state(OWinState())
            else:
                context.set_state(XWinState())
        else:
            context.set_state(XTurnState())

    def is_game_over(self):
        return False


class XWinState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return True

class OWinState(GameState):
    def next(self, context: GameContext, player: Player, is_own: bool):
        pass

    def is_game_over(self) -> bool:
        return True