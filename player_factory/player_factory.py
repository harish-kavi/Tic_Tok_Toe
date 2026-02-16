from abc import ABC,abstractmethod
from player_factory.player import Player


class PlayerFactory(ABC):
    @abstractmethod
    def create_player(self,symbol,player_statergy):
        pass


class HumanPlayerFactory(PlayerFactory):
    def create_player(self,symbol,player_statergy):
        return Player(symbol,player_statergy)
