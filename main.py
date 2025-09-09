from random import randint
from turtle import Turtle, Screen


turtle = Turtle()
turtle.shape("turtle")

screen = Screen()
screen.colormode(255)


def draw_shape(_turtle, number_of_sides):
    for _ in range(number_of_sides):
        _turtle.forward(100)
        _turtle.right(360 / number_of_sides)


def random_color():
    return randint(0, 255), randint(0, 255), randint(0, 255)


for shape_sides in range(3, 10 + 1):
    turtle.pencolor(random_color())
    draw_shape(turtle, shape_sides)


screen.exitonclick()
