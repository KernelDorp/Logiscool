import turtle #this is a special tool that we'll need later
from manim import * #this is also a special tool that we'll need later, and btw, if you don't have manim installed, it won't work.
if __name__ == "__main__":
    height = 8
    for row in range(1, height - 1):

        for space in range(height-row):
            print(" ", end = "")
        for star in range(2 * row - 1):
            print("*", end = "")
        print("")
    for i in range(2):
        for space in range(height - 2):
            print(" ", end = "")
        print("|||")




    tscreen= turtle.getscreen()
    tactor = turtle.Turtle()

    tactor.penup()
    tactor.setposition(-21, -200)
    tactor.pendown()
    tactor.color("brown")
    tactor.begin_fill()
    for i in range(4):
        tactor.forward(40)
        tactor.left(90)
    tactor.end_fill()

    sizes = [ 220, 180, 140]
    heights = [ -160, -70, 20]
    tactor.color("green")
    for i in range(3):
        tactor.penup()
        tactor.setposition(-sizes[i]/2, heights[i])
        tactor.pendown()
        tactor.begin_fill()
        for j in range(3):
            tactor.forward(sizes[i])
            tactor.left(120)
        tactor.end_fill()


    xlist = [ -60, 20, 70, -20, 35, -30, 15]
    ylist = [ -135, -120, -145, -40, -50, 45, 75]
    cl = [ "red", "yellow", "blue", "orange", "pink", "red", "yellow"]
    tactor.penup()
    for i in range(7):
        tactor.setposition(xlist[i], ylist[i])
        tactor.dot(18, cl[i])



    tactor.setposition( -30, 150)
    tactor.setheading(0)
    tactor.pendown()
    tactor.color("gold")
    tactor.begin_fill()
    for i in range(5):
        tactor.forward(60)
        tactor.right(144)
    tactor.end_fill()
    tactor.penup()
    tactor.setposition(0, 140)
    tactor.dot(24, "gold")
    print("", end = "")
    tactor.hideturtle()
    tactor.exitonclick()










else:
    class MyScene(Scene):
        def construct(self):
            a = Square()

            self.play(Create(a))
