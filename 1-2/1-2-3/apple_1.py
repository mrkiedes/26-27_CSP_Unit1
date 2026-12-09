#   a123_apple_1.py
import turtle as trtl

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file
wn.bgpic("background.gif")

ground_height = -200
apple = trtl.Turtle()

drawer = trtl.Turtle()
drawer.goto(0, 100)


#-----functions-----
# given a turtle, set that turtle to be shaped by the image file
def draw_apple(active_apple):
  active_apple.shape(apple_image)
  draw_letter("A")
  wn.update()

def drop_apple():
    apple.goto(apple.xcor(), ground_height)

def draw_letter(current_letter):
    drawer.color("white")
    drawer.write(current_letter, font=("Arial", 74, "bold"))

#-----function calls-----
draw_apple(apple)

# Method for keybinding a
wn.onkeypress(drop_apple, "a")

# Watches for event to respond to
wn.listen()


wn.mainloop()