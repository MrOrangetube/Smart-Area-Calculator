from gui import showMainMenu, circleMenu
from functions_hamza import triangleMenu
from functions_yahia import quadrilateralMenu

on = 1
while on == 1:
    shape = showMainMenu()

    if shape == 'Circle':
        circleMenu()
    elif shape == 'Triangle':
        triangleMenu()
    elif shape == 'Quadrilateral':
        quadrilateralMenu()
    else:
        on = 0
