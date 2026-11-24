def choose():
    a = input("Task 4 or Task 5?")
    if a == 4:
        task = 4
        time.sleep(0.5)
        print("Task %s: Initializing:" % task)
        for i in range(7):
            time.sleep(0.5)
            print("..........................")
        turtle_screen = turtle.getscreen()
        turtle_actor = turtle.Turtle()
        turtle_actor.color("red")
        turtle_actor.fillcolor("yellow")
        turtle_actor.begin_fill()
        for j in range(3):
            turtle_actor.forward(100)
            turtle_actor.left(120)
        turtle_actor.end_fill()
        turtle.exitonclick()
    else:
        task = 5
        time.sleep(0.5)
        print("Task %s: Initializing:" % task)
        for i in range(7):
            time.sleep(0.5)
            print("..........................")
        turtle_screen = turtle.getscreen()
        turtle_actor = turtle.Turtle()
        color_list = ["red", 'yellow', 'blue', 'green', 'pink', 'orange']
        for j in range(3, 9):
            turtle_actor.color(color_list[8 - i])
            turtle_actor.fillcolor(color_list[8 - i])
            turtle_actor.begin_fill()
            for k in range(11 - i):
                turtle_actor.forward(60)
                turtle_actor.left(360 / (11 - i))
            turtle_actor.end_fill()
        turtle.exitonclick()

#Task 1
import time
import turtle
task = 1
time.sleep(0.5)
print("Task %s: Initializing:" %task)
for a in range(7):
    time.sleep(0.5)
    print(".........................")
for i in range(1,10):
    for j in range(i):
        print(i, end='')
    print("")
#Task 2
task += 1
time.sleep(0.5)
print("Task %s: Initializing:" %task)
for i in range(7):
    time.sleep(0.5)
    print("..........................")
for j in range(1300, 2101):
    print(j, end=' ')
print("")


#Task 3
first_name = ["Amy","Jake","Raymond","Charles"]
last_name = ["Peralta", "Santiago", "Holt","Boyle"]
task += 1
time.sleep(0.5)
print("Task %s: Initializing:" %task)
for i in range(7):
    time.sleep(0.5)
    print("..........................")
for j in first_name:
    for k in last_name:
        print(j, k)


#Task 4 and 5
choose()

#Task 6
actor = turtle.Turtle()
screen = turtle.Screen()

