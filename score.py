from turtle import Turtle

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.color("black")

        self.score = 0
        
        self.hideturtle()
        self.penup()
        self.goto(0, 210)
        self.write(f"score: {self.score}", align="center" , font= ("lethal", 24, "normal") )

    def increase(self):
        self.clear()
        self.score+=1
        self.write(f"score: {self.score}", align="center" , font= ("lethal", 24, "normal") )
    def game_over(self):
        self.goto(0, 0)
        self.color("red")
        self.write(f"game is over", align="center" , font= ("Arial", 24, "normal") )

        