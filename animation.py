import turtle

# Screen setup
screen = turtle.Screen()
screen.setup(width=1.0, height=1.0)
screen.bgcolor("black")

# Turtle initialization
tu = turtle.Turtle()
tu.pensize(2)
tu.color("green")
tu.left(90)
tu.backward(100)
tu.speed(0)
tu.shape("turtle")

# Recursive function to draw the tree
def tree(i):
    if i < 10:
        return
    
    tu.forward(i)
    tu.color("orange")
    tu.circle(2)
    tu.color("brown")
    
    # Draw right branch
    tu.left(30)
    tree(i * 3 / 4)
    
    # Draw left branch
    tu.right(60)
    tree(i * 3 / 4)
    
    # Return to the starting position
    tu.left(30)
    tu.backward(i)

# Start the animation with initial length 100
tree(100)

turtle.done()