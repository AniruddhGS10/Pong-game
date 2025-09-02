from turtle import Turtle

class Ball(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")       # ball color
        self.shape("circle")      # ball shape
        self.x_pos = 0            # starting x position
        self.y_pos = 0            # starting y position
        self.goto(x=self.x_pos, y=self.y_pos)   # place ball at center
        self.x_move = 10          # step size in x direction
        self.y_move = 10          # step size in y direction
        self.move_speed = 0.1     # controls ball speed (lower = faster)

    def move(self):
        """Move the ball by updating x and y coordinates"""
        new_x = self.xcor() + self.x_move
        new_y = self.ycor() + self.y_move
        self.goto(new_x, new_y)

    def bounce_y(self):
        """Reverse vertical direction when hitting top/bottom walls"""
        self.y_move *= -1

    def bounce_x(self):
        """Reverse horizontal direction when hitting paddle"""
        self.x_move *= -1
        self.move_speed *= 0.9   # speed up ball slightly after each paddle hit

    def reset_position(self):
        """Send ball back to center after a player scores"""
        self.goto(0, 0)
        self.bounce_x()          # change direction so it doesn’t go to same side again
        self.move_speed = 0.1    # reset ball speed
