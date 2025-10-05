import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("midnight blue")
screen.title("Fractal Tree")

# Create turtle
tree = turtle.Turtle()
tree.color("lime")
tree.speed(0)
tree.left(90)  # Point upwards
tree.penup()
tree.goto(0, -250)
tree.pendown()

# Recursive tree drawing
def draw_branch(branch_length, level):
    if branch_length < 10:
        return
    tree.forward(branch_length)
    tree.left(30)
    draw_branch(branch_length * 0.7, level + 1)
    tree.right(60)
    draw_branch(branch_length * 0.7, level + 1)
    tree.left(30)
    tree.backward(branch_length)

# Run it
draw_branch(100, 0)

# Keep window open
turtle.done()
