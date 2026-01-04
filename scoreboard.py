import turtle

class ScoreBoard(turtle.Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.hideturtle()
        self.left_score = 0
        self.right_score = 0
        self.game_over = False
        self.update_score()

    def update_score(self):
        self.clear()
        self.goto(-100, 230)
        self.write(self.left_score, align="center", font=("Arial", 32, "bold"))
        self.goto(100, 230)
        self.write(self.right_score, align="center", font=("Arial", 32, "bold"))

    def left_point(self):
        self.left_score += 1
        self.update_score()
        self.check_game()

    def right_point(self):
        self.right_score += 1
        self.update_score()
        self.check_game()

    def check_game(self):
        if self.left_score >= 5 or self.right_score >= 5:
            if abs(self.left_score - self.right_score) >= 1:
                self.goto(0, 0)
                self.write("GAME OVER", align="center",
                           font=("Arial", 36, "bold"))
                self.game_over = True

    def reset(self):
        self.clear()
        self.left_score = 0
        self.right_score = 0
        self.game_over = False
        self.update_score()
