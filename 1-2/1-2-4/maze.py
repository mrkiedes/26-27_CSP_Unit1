import turtle as trtl
import random as rand

# Setup Turtles
maze_drawer = trtl.Turtle()
maze_drawer.left(90)
maze_drawer.pensize(5)

# Defaults
num_walls = 25
wall_length = 15
increment = 15

# Functions
def draw_door():
    maze_drawer.penup()
    maze_drawer.forward(increment * 2)
    maze_drawer.pendown()

def draw_barrier():
    maze_drawer.left(90)
    maze_drawer.forward(increment * 2)
    maze_drawer.backward(increment * 2)
    maze_drawer.right(90)

for steps in range(num_walls):
    # increment wall-length
    wall_length += increment

    if steps > 4:
        # Randomize start of the door
        door_start = rand.randint(0,wall_length - (increment * 2))
        barrier_start = rand.randint(0, wall_length)

        # Keep regenerating until they are not equal
        while(door_start == barrier_start):
            door_start = rand.randint(0, wall_length - (increment * 2))
            barrier_start = rand.randint(0, wall_length)

        # If the door is first
        if door_start < barrier_start:
            # draw to the start of door
            maze_drawer.forward(door_start)

            # Draw the door
            draw_door()

            # 40 Past the door
            maze_drawer.forward(barrier_start)

            # Draw the Barrier
            draw_barrier()

            # Draw the rest of the wall
            maze_drawer.forward(wall_length - door_start - (increment*2) - barrier_start)
        # Barrier comes first
        else:




    else:
        maze_drawer.forward(wall_length)

    # Turn maze_drawer left for next wall
    maze_drawer.left(90)

maze_drawer.hideturtle()

wn = trtl.Screen()
wn.mainloop()



