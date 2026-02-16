from player_strategies.player_statergy import PlayerStatery
from utility.board import Board
from utility.position import  Position




class HumanStatergy(PlayerStatery):

    def __init__(self,player_name:str):
        self.player_name=player_name

    def make_move(self,board:Board) -> Position:
        while True:
            try:
                user_input=input(f'{self.player_name},please enter row value 0 to {board.row-1} and column value 0 to {board.col-1}: ')
                x,y=user_input.split(",")
                position=Position(int(x),int(y))
                if board.is_move_valid(position):
                    return position
                print("invalid input")
            except ValueError:
                print("expeted comma seperater values")

if __name__=="__main__":
    board_1=Board(3,3)
    human_statergy=HumanStatergy("player_1")
    human_statergy.make_move(board_1)

