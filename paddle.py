from turtle import Turtle


class Paddle(Turtle):

    def __init__(self, position, width, height, move_speed):
        super().__init__()
        self.shape("square")
        self.color("white")
        self.shapesize(stretch_wid=height / 20, stretch_len=width / 20)
        self.speed("fastest")
        self.penup()
        self.goto(position)
        self.movespeed = move_speed

    def move_left(self):
        current_x = self.xcor()
        current_y = self.ycor()
        self.goto(current_x - self.movespeed, current_y)

    def move_right(self):
        current_x = self.xcor()
        current_y = self.ycor()
        self.goto(current_x + self.movespeed, current_y)