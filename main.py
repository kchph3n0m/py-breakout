from turtle import Screen
from paddle import Paddle
from ball import Ball
from brickManager import BrickManager
from scoreBoard import Scoreboard
import time

screen = Screen()
SCREEN_WIDTH = screen.cv.winfo_screenwidth() * 0.66
SCREEN_HEIGHT = screen.cv.winfo_screenheight() * 0.66

PADDLE_WIDTH = SCREEN_WIDTH * 0.07 
PADDLE_HEIGHT = SCREEN_HEIGHT * 0.03 
PADDLE_SPEED = SCREEN_WIDTH * 0.03     
PADDLE_Y_POS = -(SCREEN_HEIGHT / 2) + (SCREEN_HEIGHT * 0.1) 

BRICK_WIDTH = SCREEN_WIDTH * 0.06  
BRICK_HEIGHT = SCREEN_HEIGHT * 0.03  
NUM_BRICKS_PER_ROW = 14
BRICK_TOP_MARGIN = SCREEN_HEIGHT * 0.1  


screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
screen.bgcolor("black")
screen.title("Bustout: a Breakout clone")
screen.tracer(0)
ball = Ball()
paddle = Paddle(
    position=(0, PADDLE_Y_POS),
    width=PADDLE_WIDTH,
    height=PADDLE_HEIGHT,
    move_speed=PADDLE_SPEED
)

brick_manager = BrickManager()
brick_manager.create_bricks(
    screen_x=SCREEN_WIDTH,
    screen_y=SCREEN_HEIGHT,
    brick_width=BRICK_WIDTH,
    brick_height=BRICK_HEIGHT,
    rows=8,
    num_per_row=NUM_BRICKS_PER_ROW,
    top_margin=BRICK_TOP_MARGIN
)
scoreboard = Scoreboard(SCREEN_HEIGHT)

screen.listen()
screen.onkeypress(fun=paddle.move_left, key="a")
screen.onkeypress(fun=paddle.move_right, key="d")

while scoreboard.lives > 0:
    screen.update()
    time.sleep(0.05)
    ball.move_ball()
    for brick in brick_manager.all_bricks:
        if ball.distance(brick) < 40:
            ball.bounce_y()
            brick.hideturtle()
            brick_color = brick.pencolor()
            brick_manager.all_bricks.remove(brick)
            scoreboard.increase_score(brick_manager.brick_data[brick_color])

    if ball.ycor() < (SCREEN_HEIGHT * -0.5) + 40:
        ball.goto(0,0)
        ball.move_ball()
        scoreboard.lives -= 1
        scoreboard.update_scoreboard()
    if ball.xcor() < (SCREEN_WIDTH * -0.5) + 20 or ball.xcor() > (SCREEN_WIDTH * 0.5 -40):
        ball.bounce_x()

    if ball.distance(paddle) < 42 and ball.y_move < 0:
        ball.bounce_y()
    if ball.ycor() > (SCREEN_HEIGHT / 2 - 50):
        if not ball.increased_speed:
            ball.y_move *= 1.25
            ball.x_move *= 1.25
            ball.increased_speed = True
        ball.bounce_y()


scoreboard.game_over()
screen.update()
screen.exitonclick()