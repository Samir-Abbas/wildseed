
from turtle import *
from tkinter import *
from random import *
from math import hypot


# ---------------- SETTINGS ----------------

WIDTH = 850
HEIGHT = 600
TREE_COUNT = 5

wood_inventory = 0
trees = []


# ---------------- MAIN WINDOW ----------------

window = Tk()
window.title("Procedural Forest")
window.geometry("1100x650")
window.configure(bg="#202820")
window.resizable(False, False)


# ---------------- GAME WINDOW ----------------

game_frame = Frame(window, bg="#202820")
game_frame.pack(side=LEFT, padx=10, pady=10)

canvas = Canvas(
    game_frame,
    width=WIDTH,
    height=HEIGHT,
    highlightthickness=0
)
canvas.pack()

screen = TurtleScreen(canvas)
screen.bgcolor("#e4eddc")
screen.tracer(False)


# ---------------- INVENTORY ----------------

inventory_frame = Frame(
    window,
    bg="#303b30",
    width=210,
    height=HEIGHT
)
inventory_frame.pack(side=RIGHT, padx=10, pady=10)
inventory_frame.pack_propagate(False)

Label(
    inventory_frame,
    text="INVENTORY",
    font=("Arial", 18, "bold"),
    bg="#303b30",
    fg="white"
).pack(pady=20)

inventory_label = Label(
    inventory_frame,
    text="Wood: 0",
    font=("Arial", 16),
    bg="#303b30",
    fg="#dfbc86"
)
inventory_label.pack(pady=10)

tree_label = Label(
    inventory_frame,
    text="Trees remaining: 0",
    bg="#303b30",
    fg="white"
)
tree_label.pack(pady=10)

status_label = Label(
    inventory_frame,
    text="Click a tree to harvest it.",
    wraplength=180,
    bg="#303b30",
    fg="white"
)
status_label.pack(pady=20)


# ---------------- TREE CLASS ----------------

class Tree:

    def __init__(self, x, y):

        self.x = x
        self.y = y

        self.thickness = randint(3, 5)
        self.num_branches = 0

        # Store branch and leaf coordinates
        self.branches = []
        self.leaves = []

        # Each tree owns its own turtle
        self.turtle = RawTurtle(screen)
        self.turtle.hideturtle()
        self.turtle.speed(0)
        self.turtle.penup()
        self.turtle.goto(x, y)
        self.turtle.setheading(90)

        self.draw_tree(20, self.thickness)


    def draw_tree(self, branch_length, thickness):

        # Draw a leaf and stop recursion
        if thickness == 1:

            self.turtle.dot(5, "forestgreen")
            self.leaves.append(self.turtle.position())

            return

        # Count every wooden branch, including the stump
        self.num_branches += 1

        start = self.turtle.position()

        self.turtle.color("#795032")
        self.turtle.pensize(thickness)

        self.turtle.pendown()
        self.turtle.forward(branch_length)
        self.turtle.penup()

        end = self.turtle.position()

        # Save the branch for click detection
        self.branches.append((start, end, thickness))

        original_heading = self.turtle.heading()

        # Generate 2-3 child branches
        num_branches = randint(2, 3)

        for _ in range(num_branches):

            random_angle = randint(-60, 60)
            random_length = randint(10, 20)

            self.turtle.setheading(
                original_heading + random_angle
            )

            # Recursively generate smaller branches
            self.draw_tree(
                random_length,
                thickness - 1
            )

        # Return without drawing over existing branches
        self.turtle.penup()
        self.turtle.goto(start)
        self.turtle.setheading(original_heading)


    def is_clicked(self, x, y):

        # Check every branch
        for start, end, thickness in self.branches:

            x1, y1 = start
            x2, y2 = end

            dx = x2 - x1
            dy = y2 - y1

            length_squared = dx * dx + dy * dy

            if length_squared == 0:
                continue

            # Find closest point on the branch
            t = (
                (x - x1) * dx +
                (y - y1) * dy
            ) / length_squared

            t = max(0, min(1, t))

            closest_x = x1 + t * dx
            closest_y = y1 + t * dy

            distance = hypot(
                x - closest_x,
                y - closest_y
            )

            if distance <= thickness / 2 + 5:
                return True

        # Check every leaf
        for leaf_x, leaf_y in self.leaves:

            if hypot(x - leaf_x, y - leaf_y) <= 7:
                return True

        return False


    def harvest(self):

        # Remove only this tree's graphics
        self.turtle.clear()
        self.turtle.hideturtle()

        return self.num_branches


# ---------------- INVENTORY LOGIC ----------------

def update_inventory():

    inventory_label.config(
        text=f"Wood: {wood_inventory}"
    )

    tree_label.config(
        text=f"Trees remaining: {len(trees)}"
    )


# ---------------- HARVESTING ----------------

def add_wood(x, y):

    global wood_inventory

    # Check the most recently drawn trees first
    for tree in reversed(trees):

        if tree.is_clicked(x, y):

            collected_wood = tree.harvest()

            wood_inventory += collected_wood

            trees.remove(tree)

            status_label.config(
                text=f"Collected {collected_wood} wood!"
            )

            update_inventory()
            screen.update()

            break


# ---------------- FOREST GENERATION ----------------

def generate_forest():

    # Remove existing trees
    for tree in trees:
        tree.turtle.clear()

    trees.clear()

    # Random positions with spacing between trees
    positions = sample(range(-350, 351, 140), TREE_COUNT)

    tree_y = -100

    for x in positions:

        tree_x = x + randint(-20, 20)

        trees.append(Tree(tree_x, tree_y))

    status_label.config(
        text="A new forest has been generated."
    )

    update_inventory()
    screen.update()


# ---------------- BUTTONS ----------------

Button(
    inventory_frame,
    text="Generate Forest",
    command=generate_forest,
    bg="#52734d",
    fg="white",
    font=("Arial", 11),
    relief=FLAT,
    padx=10,
    pady=10
).pack(pady=10)


# ---------------- START GAME ----------------

screen.onclick(add_wood)

generate_forest()

window.mainloop()
