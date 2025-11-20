import turtle
import random
import math

class ShapeArt:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.bgcolor("black")
        self.screen.colormode(255)
        self.screen.tracer(0)

        self.t = turtle.Turtle()
        self.t.hideturtle()
        self.t.speed(0)

    def random_color(self):
        return (
            random.randint(0, 255),
            random.randint(0, 255),
            random.randint(0, 255)
        )

    def clear(self):
        self.t.clear()

    def draw_polygon(self, center, num_sides, side_length,
                     heading=0, pen_size=2, color=(255, 255, 255)):

        r = side_length / (2 * math.sin(math.pi / num_sides))

        self.t.penup()
        self.t.goto(center[0], center[1] - r)
        self.t.setheading(heading)
        self.t.pensize(pen_size)
        self.t.color(color)
        self.t.pendown()

        angle = 360 / num_sides
        for _ in range(num_sides):
            self.t.forward(side_length)
            self.t.left(angle)

        self.t.penup()

    def draw_nested_polygon(self, center, num_sides,
                            base_length, layers=2, ratio=0.6,
                            heading=0, pen_size=2):

        length = base_length
        for _ in range(layers):
            self.draw_polygon(
                center=center,
                num_sides=num_sides,
                side_length=length,
                heading=heading,
                pen_size=pen_size,
                color=self.random_color()
            )
            length *= ratio

    def art1(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            num_sides = 3
            size = random.randint(50, 150)
            orientation = random.randint(0, 90)
            center = (random.randint(-300, 300), random.randint(-200, 200))
            border = random.randint(1, 10)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = 0.618
            inner_size = size * reduction_ratio
            self.draw_polygon(center, num_sides, inner_size, orientation, border, self.random_color())

    def art2(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            num_sides = 4
            size = random.randint(50, 150)
            orientation = random.randint(0, 90)
            center = (random.randint(-300, 300), random.randint(-200, 200))
            border = random.randint(1, 10)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = 0.618
            inner_size = size * reduction_ratio
            self.draw_polygon(center, num_sides, inner_size, orientation, border, self.random_color())

    def art3(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            num_sides = 5
            size = random.randint(50, 150)
            orientation = random.randint(0, 90)
            center = (random.randint(-300, 300), random.randint(-200, 200))
            border = random.randint(1, 10)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = 0.618
            inner_size = size * reduction_ratio
            self.draw_polygon(center, num_sides, inner_size, orientation, border, self.random_color())

    def art4(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            num_sides = random.randint(3, 5)
            size = random.randint(50, 150)
            orientation = random.randint(0, 90)
            center = (random.randint(-300, 300), random.randint(-200, 200))
            border = random.randint(1, 10)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = 0.618
            inner_size = size * reduction_ratio
            self.draw_polygon(center, num_sides, inner_size, orientation, border, self.random_color())

    def art5(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            num_sides = 3
            size = random.randint(50, 150)
            orientation = random.randint(0, 90)
            center = (random.randint(-300, 300), random.randint(-200, 200))
            border = random.randint(1, 10)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = random.uniform(0.5, 0.8)
            layers = 2
            for _ in range(layers):
                size *= reduction_ratio
                self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

    def art6(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            center = (
                random.randint(-300, 300),
                random.randint(-200, 200)
            )
            num_sides = 4
            size = random.randint(60, 150)
            orientation = random.randint(0, 90)
            border = random.randint(1, 5)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = random.uniform(0.5, 0.8)
            inner_layers = 2
            for _ in range(inner_layers):
                size *= reduction_ratio
                self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

    def art7(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            center = (
                random.randint(-300, 300),
                random.randint(-200, 200)
            )
            num_sides = 5
            size = random.randint(60, 150)
            orientation = random.randint(0, 90)
            border = random.randint(1, 5)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = random.uniform(0.5, 0.8)
            inner_layers = 2
            for _ in range(inner_layers):
                size *= reduction_ratio
                self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

    def art8(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            center = (
                random.randint(-300, 300),
                random.randint(-200, 200)
            )
            num_sides = random.randint(3, 5)
            size = random.randint(60, 150)
            orientation = random.randint(0, 90)
            border = random.randint(1, 5)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = random.uniform(0.5, 0.8)
            inner_layers = 2
            for _ in range(inner_layers):
                size *= reduction_ratio
                self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())


    def art9(self):
        self.clear()
        for _ in range(random.randint(15, 22)):
            center = (
                random.randint(-300, 300),
                random.randint(-200, 200)
            )
            num_sides = random.randint(3, 5)
            size = random.randint(60, 150)
            orientation = random.randint(0, 90)
            border = random.randint(1, 5)

            self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())

            reduction_ratio = random.uniform(0.5, 0.8)
            inner_layers = random.randint(1, 2)
            for _ in range(inner_layers):
                size *= reduction_ratio
                self.draw_polygon(center, num_sides, size, orientation, border, self.random_color())


    def show(self):
        self.screen.update()
        self.screen.exitonclick()


class ArtMenu:
    def __init__(self):
        self.art = ShapeArt()
        self.options = {
            1: self.art.art1,
            2: self.art.art2,
            3: self.art.art3,
            4: self.art.art4,
            5: self.art.art5,
            6: self.art.art6,
            7: self.art.art7,
            8: self.art.art8,
            9: self.art.art9,
        }

    def ask_choice(self):
        while True:
            try:
                choice = int(input(
                    "Which art do you want to generate? Enter a number between 1 to 9 inclusive: "
                ))
                if 1 <= choice <= 9:
                    return choice
                print("Please enter a number from 1 to 9.")
            except ValueError:
                print("Invalid input. Please enter an integer.")

    def run(self):
        choice = self.ask_choice()
        draw_func = self.options[choice]
        draw_func()
        self.art.show()


if __name__ == "__main__":
    menu = ArtMenu()
    menu.run()
