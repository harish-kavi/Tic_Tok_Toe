from abc import ABC


class BoardGame(ABC):
    def play(self):
        pass

    def switch_player(self):
        pass

    def anounce_result(self):
        pass
