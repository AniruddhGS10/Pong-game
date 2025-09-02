from turtle import Turtle

class Paddle(Turtle):

    def __init__(self, position):
        super().__init__()
        # Paddle setup
        self.shape("square")                        # default turtle shape
        self.penup()                                # remove drawing lines
        self.color("white")                         # paddle color
        self.shapesize(stretch_wid=5, stretch_len=1) # make rectangle (tall + thin)
        self.goto(position)                         # place paddle at given position

    def move_up(self):
        """Move paddle up by 50 units"""
        new_y = self.ycor() + 50
        self.goto(self.xcor(), y=new_y)

    def move_down(self):
        """Move paddle down by 50 units"""
        new_y = self.ycor() - 50
        self.goto(self.xcor(), y=new_y)
