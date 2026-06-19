class Player:
    def __init__(self, username: str, level: int = 1, sub_level: int = 1, lives: int = 5, donuts: int = 0):
        self.username = username
        self.level = level
        self.sub_level = sub_level
        self.lives = lives
        self.donuts = donuts

    def reset_lives(self):
        self.lives = 5
        
    def lose_life(self):
        self.lives -= 1

    def add_donut(self):
        self.donuts += 1
        
    def use_donuts_for_life(self):
        if self.donuts >= 3 and self.lives < 5:
            self.donuts -= 3
            self.lives += 1
            return True
        return False
        
    def is_game_over(self):
        return self.lives <= 0
    
    def advance_level(self):
        # We can implement specific logic based on sub_level advancement
        self.sub_level += 1
        if self.sub_level > 3:  # Let's say each level has 3 sub-levels for now
            self.sub_level = 1
            self.level += 1
