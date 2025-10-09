from game_context import GameContext,OWinState,XWinState
from player import Player
from board import Board
from player_statergy import PlayerStatery
from symbol import Symbol
from human_statergy import HumanStatergy
from abc import ABC

class BoardGame(ABC):
    def play(self):
        pass

    def switch_player(self):
        pass

    def anounce_result(self):
        pass

class TicTokToe(BoardGame):
    def __init__(self,x_statergy:PlayerStatery,o_statergy:PlayerStatery,row:int,col:int):
        self.board=Board(row,col)
        self.player_x=Player(Symbol.X,x_statergy)
        self.player_o=Player(Symbol.O,o_statergy)
        self.current_player=self.player_x
        self.game_context=GameContext()


    def play(self):
        while not self.game_context.is_game_over():
            self.board.print_board()
            move=self.current_player.player_statergy.make_move(self.board)
            self.board.make_move(move,self.current_player.get_symbol())
            self.board.check_game_state(self.game_context,self.current_player)
            self.switch_player()
        self.anounce_result()


    def switch_player(self):
        if self.current_player.get_symbol()==Symbol.X:
            self.current_player=self.player_o
        else:
            self.current_player=self.player_x

    def anounce_result(self):
        self.board.print_board()
        current=self.game_context.get_current_state()
        if isinstance(current,XWinState):
            print("X WIN")
        elif isinstance(current,OWinState):
            print("0 WIN")
        else:
            print(" match draw")

if __name__ == "__main__":
    player_x=HumanStatergy("HARISH")
    player_0=HumanStatergy("MADHESH")
    tic_tak_toe=TicTokToe(player_x,player_0,3,3)
    tic_tak_toe.play()