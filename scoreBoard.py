from turtle import Turtle

ALIGNMENT = "center"
FONT = ("Arial", 16, "normal")

class Scoreboard(Turtle):

    def __init__(self, screen_height):
        super().__init__()
        self.score = 0
        self.high_score = 0
        self.lives = 3
        self.penup()
        self.scoreboard_pos = screen_height / 2 - 40
        self.goto(0, self.scoreboard_pos)
        self.color("white")
        self.hideturtle()
        self.score_file = "high_score.txt"
        try:
            with open(self.score_file, "r") as file:
                print(f"Success: '{self.score_file}' was found.")
                self.high_score = int(file.read().strip())

        except FileNotFoundError:
            print(f"Error: '{self.score_file}' not found. Creating it now.")
            with open(self.score_file, "w") as file:
                file.write("0")
                print(f"Success: '{self.score_file}' has been created.")
            
        self.write(f"Score: {self.score}  High Score: {self.high_score} Lives: {self.lives}", False, align=ALIGNMENT, font=FONT)

    def update_scoreboard(self):
        if self.score > self.high_score:
            self.high_score = self.score
        self.clear()
        self.write(f"Score: {self.score}  High Score: {self.high_score} Lives: {self.lives}", False, align=ALIGNMENT, font=FONT)

    def increase_score(self, points):
        self.score += points
        self.update_scoreboard()


    
    def update_highscore(self):
        if self.score > self.high_score:
            with open(self.score_file, "w") as f:
                f.write(f"{self.score}")

    def reset_sb(self):
        if self.score > self.high_score:
            self.high_score = self.score
        self.score = 0
        self.update_scoreboard()

    def game_over(self):
        self.color("white")
        self.penup()
        self.hideturtle()
        self.goto(0,0)
        self.update_highscore()
        self.write("Game Over!", align=ALIGNMENT, font=("Arial", 25, "bold"))