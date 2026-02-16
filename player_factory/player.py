from player_strategies.concerte_strategies.human_statergy import PlayerStatery
from common_enum.symbol import Symbol

class Player:

    def __init__(self,symbol:Symbol,player_statergy:PlayerStatery):
        self.symbol=symbol
        self.player_statergy=player_statergy

    def get_symbol(self) -> Symbol:
        return self.symbol

    def get_player_statergy(self) -> PlayerStatery:
        return self.player_statergy
