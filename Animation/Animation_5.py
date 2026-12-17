import turtle
import time

# Screen setup
screen = turtle.Screen()
screen.setup(800, 500)
screen.bgcolor("lightblue")
screen.title("Cute Animal Animation")
screen.tracer(0)

# Ground
ground = turtle.Turtle()
ground.penup()
ground.goto(-400, -100)
ground.color("green")
ground.pensize(5)
ground.pendown()
ground.forward(800)
ground.hideturtle()

# Turtle character
animal = turtle.Turtle()
animal.shape("turtle")
animal.color("darkgreen")
animal.shapesize(3)
animal.penup()
animal.goto(-350, -60)
animal.setheading(0)
animal.speed(0)

# Sun
sun = turtle.Turtle()
sun.shape("circle")
sun.color("yellow")
sun.penup()
sun.goto(300, 180)
sun.shapesize(4)

# Animation
while True:
    animal.forward(5)

    if animal.xcor() > 350:
        animal.goto(-350, -60)

    screen.update()
    time.sleep(0.03)

turtle.done()
