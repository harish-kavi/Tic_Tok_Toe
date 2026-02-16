import typing

from controller.board_games import BoardGame
from game_state_handler.context.game_context import GameContext
from game_state_handler.concerte_state.b_win_state import BWinState
from game_state_handler.concerte_state.a_win_state import AWinState
from game_state_handler.concerte_state.o_win_state import OWinState
from game_state_handler.concerte_state.x_win_state import XWinState
from utility.board import Board
from player_strategies.player_statergy import PlayerStatery
from common_enum.symbol import Symbol
from player_strategies.concerte_strategies.human_statergy import HumanStatergy
from player_factory.player_factory import HumanPlayerFactory


class TicTokToe(BoardGame):
    def __init__(self,player_statergies:typing.List[PlayerStatery],size:int):
        self.board=Board(size,size)
        self.players=[]
        symbol_list=list(Symbol)
        human_player_factory=HumanPlayerFactory()
        for i in range(len(player_statergies)):
            game_players=human_player_factory.create_player(symbol_list[i],player_statergies[i])
            self.players.append(game_players)
        print(self.players)

        self.current_player=0
        self.game_context=GameContext()


    def play(self):
        while not self.game_context.is_game_over():
            self.board.print_board()
            move=self.get_current_player().player_statergy.make_move(self.board)
            self.board.make_move(move, self.get_current_player().symbol)
            self.board.check_game_state(self.game_context,self.get_current_player())
            current = self.game_context.get_current_state()
            # if not isinstance(current, XWinState) and not isinstance(current, OWinState) and not isinstance(current, AWinState) and not isinstance(current, BWinState) :
            if  not any([isinstance(current,XWinState),isinstance(current,OWinState),isinstance(current,AWinState),isinstance(current,BWinState)]):
                 self.switch_player()
        self.anounce_result()


    def switch_player(self):
            self.current_player=(self.current_player+1)%len(self.players)

    def get_current_player(self):
        return self.players[self.current_player]



    def anounce_result(self):
        self.board.print_board()
        current=self.game_context.get_current_state()
        if any([isinstance(current, XWinState), isinstance(current, OWinState), isinstance(current, AWinState),
                    isinstance(current, BWinState)]):
            print(f'{self.get_current_player().player_statergy.player_name} WIN')
        else:
            print(" match draw")

if __name__ == "__main__":
    player_x=HumanStatergy("HARISH")
    player_0=HumanStatergy("MADHESH")
    player_a=HumanStatergy("GOKUL")
    player_b=HumanStatergy("NAVEEN")
    tic_tak_toe=TicTokToe([player_x,player_0,player_a,player_b],5)
    tic_tak_toe.play()