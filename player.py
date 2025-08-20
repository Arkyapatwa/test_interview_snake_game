class Player:
    def __init__(self, name):
        self.name = name
        self.dice_roll_history = []
        self.position_history = []
        self.win_status = 0
        
    def get_dice_roll_history(self):
        return self.dice_roll_history
    
    def get_position_history(self):
        return self.position_history
    
    def get_win_status(self):
        return self.win_status
    
    def add_dice_roll_history(self, dice_number):
        self.dice_roll_history.append(dice_number)
        
    def add_position_history(self, position):
        self.position_history.append(position)
        
    def set_win_status(self):
        self.win_status = 1
        
    def get_all_data(self):
        return {
            "name": self.name, 
            "dice_roll_history": self.dice_roll_history,
            "position_history": self.position_history,
            "win_status": self.win_status
        }
    