import turtle

screen = turtle.Screen()
pen = turtle.Turtle()

try:
    num_shapes = int(input("How many shapes should be drawn? "))
    if num_shapes < 1:
        raise ValueError("Number of shapes must be at least 1.")

    sides = int(input("How many sides should each shape have? "))
    if sides < 3:
        raise ValueError("Each shape must have at least 3 sides.")

    size = int(input("How long should each side be? "))
    if size < 1:
        raise ValueError("Side length must be at least 1.")

    pen_color = input("Enter a pen color: ").strip()
    if not pen_color:
        raise ValueError("Pen color cannot be empty.")
    pen.color(pen_color)
except Exception as e:
    print("An error occurred while collecting inputs.")
    print("Error details:", e)
else:
    angle = 360 / sides
    angle_between_shapes = 360 / num_shapes

    for _ in range(num_shapes):
        for _ in range(sides):
            pen.forward(size)
            pen.left(angle)
        pen.left(angle_between_shapes)

screen.mainloop()
