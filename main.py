class Answer(Turtle):
    def __init__(self, x, y, text, is_right, text_color="black"):
        super().__init__("turtle")
        self.is_right = is_right
        self.penup()
        self.speed(8)
        self.color(text_color)


        # надпис праворуч від черепашки
        self.goto(x + 25, y - 8)
        self.write(text, font=("Arial", 16))
        self.goto(x, y) 


class Game:
    def __init__(self):
        self.current_level = 0
        self.player = Player(self)
        self.text_colors = ["black", "blue", "purple", "darkgreen", "brown"]
        self.levels = []  # список рівнів
        self.answers = [] # список відпов. (Answer)
        self.answered_question = False
