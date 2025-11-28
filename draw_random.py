from turtle import Turtle, Screen
import random
import time
window = Screen()
window.setup(width=600, height=600)
window.bgcolor("black")


first_turtle = Turtle("turtle")
first_turtle.speed("fast")
first_turtle.color("white")


secand_turtle = Turtle("square")
secand_turtle.speed("fast")
secand_turtle.color("orange")

#tuple (immutable)


my_angles = (0, 90, 180, 270)
my_distance = (5, 10, 20, 40, 80, 100, 120)
my_colors = ("red", "blue", "green", "white", "gray", "yellow", "brown", "purple")
my_size = (5, 6, 7, 8, 9, 10, 11, 12, 13, 16)
loop_count =(5, 10, 15, 20, 25, 30, 35, 40)



def draw_random(turtle_name):
    for _ in range(random.choice(loop_count)):
        turtle_name.color(random.choice(my_colors))
        turtle_name.pensize(random.choice(my_size))
        turtle_name.forward(random.choice(my_distance))
        turtle_name.left(random.choice(my_angles))





draw_random(first_turtle)
draw_random(secand_turtle)

window.exitonclick()