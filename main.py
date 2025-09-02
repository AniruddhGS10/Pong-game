from turtle import Screen
from paddle import Paddle
from ball import Ball
from score import Score
import time

# -------------------- SETUP --------------------

# Create the game window
screen = Screen()
screen.tracer(0)   # turns off auto screen updates (we’ll control it manually)
screen.setup(width=800, height=600)   # game area size
screen.bgcolor("black")               # background color
screen.title("Pong")                  # window title

# Create right and left paddles, ball, and scoreboard
r_paddle = Paddle((350, 0))
l_paddle = Paddle((-350, 0))
ball = Ball()
score = Score()

# -------------------- CONTROLS --------------------

# Keyboard controls for moving paddles
screen.listen()
screen.onkey(fun=r_paddle.move_up, key="Up")       # Right paddle up
screen.onkey(fun=r_paddle.move_down, key="Down")   # Right paddle down
screen.onkey(fun=l_paddle.move_up, key="w")        # Left paddle up
screen.onkey(fun=l_paddle.move_down, key="s")      # Left paddle down

# -------------------- GAME LOOP --------------------

game_is_on = True
while game_is_on:
    time.sleep(ball.move_speed)  # control ball speed (slows down the loop)
    screen.update()              # refresh the screen
    ball.penup()
    ball.move()

    # Bounce ball off the top and bottom walls
    if ball.ycor() >= 280 or ball.ycor() <= -280:
        ball.bounce_y()

    # Bounce ball off right paddle
    if ball.distance(r_paddle) < 50 and ball.xcor() >= 320:
        ball.bounce_x()

    # Bounce ball off left paddle
    if ball.distance(l_paddle) < 50 and ball.xcor() <= -320:
        ball.bounce_x()

    # Ball goes out on the right side -> left player scores
    if ball.xcor() >= 380:
        ball.reset_position()
        score.l_point()

    # Ball goes out on the left side -> right player scores
    if ball.xcor() <= -380:
        ball.reset_position()
        score.r_point()

# Close the game when clicking the screen
screen.exitonclick()
