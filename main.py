from gui import showMainMenu, circleMenu, triangleMenu, quadrilateralMenu
on = 1
while on == 1:
    shape = showMainMenu()

    if shape == "Circle":
        circleMenu()
    elif shape == "Triangle":
        triangleMenu()
    elif shape == "Quadrilateral":
        quadrilateralMenu()
