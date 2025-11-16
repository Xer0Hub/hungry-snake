from turtle import Turtle

FONT = ('Courier', 15, 'normal')
ALIGNMENT = 'center'
#Will need turtle.write and turtle.clear
#We put what we want to inheret in the class (), then call it with super() method so self is the inheretence.

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        self.ht()
        self.goto(0, 260)
        self.color('red')
        self.write(f'SCORE: {self.score}', move=False, align=ALIGNMENT, font=FONT)

    def increase_score(self):
        self.clear()
        self.score += 1
        self.write(f'SCORE = {self.score}', move=False, align=ALIGNMENT, font=FONT)

    def game_over(self):
        self.goto(0, 0)
        self.write('GAME OVER', align=ALIGNMENT, font=FONT)