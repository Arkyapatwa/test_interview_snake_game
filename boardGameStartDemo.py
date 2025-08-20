from player import Player
from dice import Dice
from game_board import GameBoard
from play_game import PlayGame
from collections import deque

class BoardGameDemo:
    def __init__(self, size):
        self.size = size
    
    def main(self):
        player1 = Player("Player1")
        player2 = Player("Player2")
        player3 = Player("Player3")
        player4 = Player("Player4")
        
        board = GameBoard(size=self.size)
        dice = Dice()
        
        play_game = PlayGame(board=board)
        
        queue = deque([player1, player2, player3, player4])
        
        while not play_game.game_ended:
            
            current_player = queue.popleft()
            
            dice_number = dice.roll_dice()
            
            play_game.add_dice_roll_history(current_player, dice_number=dice_number)
            play_game.add_position_history(current_player, dice_number=dice_number)
            
            if current_player.get_win_status():
                play_game.game_ended = True
                play_game.winner = current_player.name
                
            queue.append(current_player)
                
        winner = play_game.winner
        all_player_data = []
        while queue:
            current_player = queue.popleft()
            all_player_data.append(current_player.get_all_data())
            
        return {
            "winner": winner,
            "players_data": all_player_data
        }
        

n = int(input("Enter Board Size: "))
game = BoardGameDemo(n)
result = game.main()
        
print(result)        