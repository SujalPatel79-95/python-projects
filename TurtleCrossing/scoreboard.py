from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 1
        
    def display_level(self):
        self.penup()
        self.hideturtle()
        self.goto(-215, 260)
        self.write(arg=f"Level: {self.level}", align='center', font=FONT)
        
    def update_scoreboard(self):
        self.level += 1
        self.clear()
        self.penup()
        self.hideturtle()
        self.goto(-215, 260)
        self.write(arg=f"Level: {self.level}", align='center', font=FONT)
    
    def game_over(self):
        self.goto(0, 0)
        self.write(arg='GAME OVER', align='center', font=FONT)