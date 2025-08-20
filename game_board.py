class GameBoard:
    def __init__(self, size):
        self.size = size
        self.board = []
        
    def create_board(self):
        self.board = [i for i in range(self.size * self.size)]
    