import turtle as trtl

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)

drawer = trtl.Turtle()

# Function
def draw_c():
    drawer.write("C", font=("Arial", 74, "bold"))

# Event Calls
# Method for keybinding c
wn.onkeypress(draw_c, "c")

# Watches for event to respond to
wn.listen()

wn.mainloop()