from player import Player
from game_board import GameBoard

class PlayGame:
    def __init__(self, board: GameBoard):
        self.board = board
        self.game_ended = False
        self.winner = ""
    
    def add_dice_roll_history(self, player: Player, dice_number):
        player.add_dice_roll_history(dice_number=dice_number)
        
    def add_position_history(self, player: Player, dice_number):
        position_history = player.get_position_history()
        board_size = self.board.size
        len_board = board_size * board_size
        
        last_position = position_history[-1] if position_history else 0
        if last_position + dice_number <= len_board:
            player.add_position_history(last_position + dice_number)
            if last_position + dice_number == len_board:
                self.mark_end_game(player)
        else:
            player.add_position_history(last_position)
            
    def mark_end_game(self, player: Player):
        player.set_win_status()
    
        