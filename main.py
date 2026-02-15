import time
from turtle import Screen
from skate import Skate 
from score import Score
from ball import Ball
import pygame

pygame.mixer.init()


ball = Ball()

screen = Screen()
screen.setup(width=600, height=500)
screen.delay(0)
score = Score()
skate = Skate()

screen.bgcolor("white")
screen = Screen()
screen.listen()
screen.tracer(0)

game_is_on  = True

screen.onkeypress(skate.press_left, "Left")
screen.onkeypress(skate.press_right, "Right")
screen.onkeyrelease(skate.release_key, "Left")
screen.onkeyrelease(skate.release_key, "Right")
ball.setheading(60)
skate.move()
while game_is_on:
    screen.update()
    ball.speed(1)
    ball.move()
    ball.penup()

    
    time.sleep(0.0001)

    if skate.xcor() > 280:
        skate.stop_left()
    elif skate.xcor() < -280: 
        skate.stop_right()
    if ball.xcor() > 280:
        ball.bounce_x()
    if ball.xcor() < -280:
        ball.bounce_x()
    if ball.ycor() > 230:
        ball.bounce_y()
    if ball.ycor() < -234:
        game_is_on = False
        score.game_over()
        ball.game_over()

        
    if ball.ycor() < -220:
        if skate.xcor() - 80 <= ball.xcor() <= skate.xcor() + 80:
            ball.bounce_y()
            score.increase()
            ball.bounce_music()
            
        
            

            





        
        
    



screen.exitonclick()

