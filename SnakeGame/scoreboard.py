from turtle import Turtle
ALIGNMENT = 'center'
FONT = ("Courier", 16, "normal")

class ScoreBoard(Turtle):
    
    def __init__(self):
        super().__init__()
        self.color('white')
        self.hideturtle()
        self.penup()
        self.goto((0, 270))
        self.score = 0
        with open('data.txt', mode='r') as data:
            self.highscore = int(data.read())
        self.score_refresh()
    
    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open('data.txt', mode='w') as data:
                data.write(f"{self.highscore}")
        self.score = 0
        self.score_refresh()
        
    # def game_over(self):
    #     self.goto(0, 0)
    #     self.write(arg='GAME OVER', align=ALIGNMENT, font=FONT)
    
    def score_refresh(self):
        self.clear()
        self.write(arg=f'Score: {self.score} High Score: {self.highscore}', align=ALIGNMENT, font=FONT)