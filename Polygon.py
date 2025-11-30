import turtle
turtle.Screen().bgcolor("purple")
turtle.Screen().setup(600,700)
polygon= turtle.Turtle()

num_sides=20
sidelength=50
angle=360/num_sides
for i in range(num_sides):
    polygon.forward(sidelength)
    polygon.right(angle)

turtle.done()