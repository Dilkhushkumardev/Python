
import turtle
import random
import math

# Screen setup
screen = turtle.Screen()
screen.setup(900, 700)
screen.bgcolor("black")
screen.title("Animated Galaxy")
screen.tracer(0)

# Galaxy drawing
pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)

colors = ["cyan", "blue", "magenta", "purple", "white"]

for i in range(180):
    pen.pencolor(colors[i % len(colors)])
    pen.pensize(2)
    pen.circle(i * 0.7)
    pen.left(61)

# Create stars
stars = []

for i in range(60):
    star = turtle.Turtle()
    star.shape("circle")
    star.color("white")
    star.penup()
    star.speed(0)
    star.shapesize(0.1, 0.1)

    star.goto(
        random.randint(-430, 430),
        random.randint(-330, 330)
    )

    stars.append(star)

# Animation function
def animate():
    for star in stars:
        x = star.xcor()
        y = star.ycor() + random.uniform(0.5, 2)

        if y > 340:
            y = -340

        star.goto(x, y)

    screen.update()
    screen.ontimer(animate, 30)

animate()

turtle.done()
