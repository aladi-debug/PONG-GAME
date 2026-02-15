from turtle import Screen
import turtle
import random
import time
import pygame
screen = Screen()

turtle.colormode(255)


class Ball(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")



    def bounce_y(self):
        new_h = -self.heading()
        self.setheading(new_h)

    def bounce_x(self):
        new_h = 180 - self.heading()
        self.setheading(new_h)

    def move(self):
        
        self.forward(1)
        
    def bounce_music(self):
        pygame.mixer.init()
        pygame.mixer.music.load("bounce.ogg") 
        pygame.mixer.music.play()

    def game_over(self):
        pygame.mixer.init()
        pygame.mixer.music.load("failed.mp3") 
        pygame.mixer.music.play()





        


        

