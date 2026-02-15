from turtle import Turtle, Screen
STARTING_POSITIONS = (20, -230)

screen = Screen()

class Skate(Turtle):
    def __init__(self):
        
        super().__init__()
        self.shape("square")
        self.shapesize(1, 6, 5)
        self.penup()
        self.goto(STARTING_POSITIONS)
        self.MOVING = 0

    def press_left(self):
        self.MOVING = -1

    def press_right(self):
        self.MOVING = 1

    def release_key(self):
        self.MOVING = 0

    def move(self):
        if self.MOVING == -1:
            self.backward(10)
        elif self.MOVING == 1:
            self.forward(10)
            

        screen.ontimer(self.move, 20)
    


    def stop_left(self):
        self.backward(10)

    def stop_right(self):
        self.forward(10)
    


