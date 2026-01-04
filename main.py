import turtle
import time
from paddle import Paddle
from ball import Ball
from scoreboard import ScoreBoard

# SCREEN
screen = turtle.Screen()
screen.bgcolor("black")
screen.setup(width=800, height=600)
screen.title("Pong Game")
screen.tracer(0)

# MID LINE
mid = turtle.Turtle()
mid.color("white")
mid.width(3)
mid.hideturtle()
mid.penup()
mid.goto(0, 300)
mid.pendown()
mid.goto(0, -300)

# PADDLES
right = Paddle((370, 0))
left = Paddle((-370, 0))

screen.listen()
screen.onkey(right.move_up, "Up")
screen.onkey(right.move_down, "Down")
screen.onkey(left.move_up, "w")
screen.onkey(left.move_down, "s")

# BALL & SCORE
ball = Ball()
scoreboard = ScoreBoard()

# RESET FUNCTION
def reset_game():
    scoreboard.reset()
    ball.reset_position()

screen.onkey(reset_game, "r")

# GAME LOOP
while True:
    time.sleep(0.02)
    screen.update()

    if not scoreboard.game_over:
        ball.move()

    # WALL COLLISION
    if ball.ycor() > 280 or ball.ycor() < -280:
        ball.bounce_y()

    # PADDLE COLLISION
    if ball.distance(right) < 50 and ball.xcor() > 340:
        ball.bounce_x()

    if ball.distance(left) < 50 and ball.xcor() < -340:
        ball.bounce_x()

    # MISS
    if ball.xcor() > 390:
        scoreboard.left_point()
        ball.reset_position()

    if ball.xcor() < -390:
        scoreboard.right_point()
        ball.reset_position()


screen.exitonclick()
