from turtle import Turtle

class BrickManager(Turtle):

    def __init__(self):
        super().__init__()
        self.all_bricks = []
        self.brick_data = {
            "red": 7,
            "orange": 5,
            "green": 3,
            "yellow": 1
        }
        self.hideturtle()
        self.color_order = list(self.brick_data.keys())

    def create_bricks(self, screen_x, screen_y, brick_width, brick_height, rows, num_per_row, top_margin):
        gap = screen_x * 0.01
        total_row_width = (num_per_row * brick_width) + ((num_per_row - 1) * gap)
        start_x = -(total_row_width / 2) + (brick_width / 2)
        start_y = (screen_y / 2) - top_margin

        for i in range(rows):
            brick_y_pos = start_y - i * (brick_height + gap)
            
            for j in range(num_per_row):
                brick_x_pos = start_x + j * (brick_width + gap)
                
                new_brick = Turtle(shape="square")
                new_brick.shapesize(stretch_wid=brick_height / 20, stretch_len=brick_width / 20)
                new_brick.penup()
                color_index = i // 2
                new_brick.color(self.color_order[color_index])
                
                new_brick.goto(brick_x_pos, brick_y_pos)
                self.all_bricks.append(new_brick)
