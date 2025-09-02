from turtle import Turtle

class Score(Turtle):

    def __init__(self):
        super().__init__()
        self.color("white")      # scoreboard text color
        self.penup()
        self.hideturtle()        # hide the turtle icon (we only want text)
        self.l_score = 0         # left player score
        self.r_score = 0         # right player score
        self.update_score()      # show initial score

    def update_score(self):
        """Refresh the scoreboard with latest scores"""
        self.clear()  # clear old score before writing new one
        # Left player score
        self.goto(x=-100, y=200)
        self.write(self.l_score, align="center", font=("Courier", 80, "normal"))
        # Right player score
        self.goto(x=100, y=200)
        self.write(self.r_score, align="center", font=("Courier", 80, "normal"))

    def l_point(self):
        """Add a point to the left player"""
        self.l_score += 1
        self.update_score()

    def r_point(self):
        """Add a point to the right player"""
        self.r_score += 1
        self.update_score()
