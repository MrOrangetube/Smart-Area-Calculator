from gui import showMainMenu, circleMenu

shape = showMainMenu()

if shape == "Circle":
    circleMenu()
elif shape == "Triangle":
    print("Triangle menu coming soon")
elif shape == "Quadrilateral":
    print("Quadrilateral menu coming soon")