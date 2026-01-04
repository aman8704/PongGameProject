import turtle
import random

class Ball(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.speed(0)
        self.shape("circle")
        self.color("red")
        self.penup()
        self.goto(0, 0)

        self.dx = 4
        self.dy = 4

    def move(self):
        self.goto(self.xcor() + self.dx, self.ycor() + self.dy)

    def bounce_y(self):
        self.dy *= -1

    def bounce_x(self):
        self.dx *= -1

    def reset_position(self):
        self.goto(0, 0)

        # reset speed
        self.dx = 4
        self.dy = 4

        # random direction after reset
        self.dx *= random.choice([1, -1])
        self.dy *= random.choice([1, -1])
