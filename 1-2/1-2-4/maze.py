import turtle as trtl

# Setup Turtles
maze_drawer = trtl.Turtle()
maze_drawer.left(90)
maze_drawer.pensize(5)

# Defaults
num_walls = 25
wall_length = 15
increment = 15

for steps in range(num_walls):
    # increment wall-length
    wall_length += increment

    if steps > 4:
        # draw to the start of door
        maze_drawer.forward(10)

        # Draw the door
        maze_drawer.penup()
        maze_drawer.forward(increment * 2)
        maze_drawer.pendown()

        # Draw the rest of the wall
        maze_drawer.forward(wall_length - 10 - (increment*2))
    else:
        maze_drawer.forward(wall_length)

    # Turn maze_drawer left for next wall
    maze_drawer.left(90)

maze_drawer.hideturtle()

wn = trtl.Screen()
wn.mainloop()



