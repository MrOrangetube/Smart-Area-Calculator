import math
from tkinter import messagebox
def circleArea(value, value_type):
    if value_type == 'diameter':
        radius = value / 2
    else:
        radius = value
    area = math.pi * radius ** 2
    return area

def squareArea(side):
    area = side * side
    return area

def rectangleArea(length, width):
    area = length * width
    return area

def rhombusArea(d1, d2):
    area = (d1 * d2) / 2
    return area

def parallelogramArea(base, height):
    area = base * height
    return area

def showResult(shape, area):
    message = 'The area of the ' + shape + " is " + str(round(area, 2)) + ' square units.'
    messagebox.showinfo('Result', message)

def validateInput(text):
    if text == None:
        return 0, 0
    text = text.strip()
    dots = 0
    digits = 0
    for ch in text:
        if ch == ".":
            dots = dots + 1
        elif ch in '0123456789':
            digits = digits + 1
        else:
            return 0, 0
    if dots > 1 or digits == 0:
        return 0, 0
    value = float(text)
    if value <= 0:
        return 0, 0
    return value, 1

def saveResult(shape, area, filename):
    try:
        file = open(filename, "a")            # "a" = append, keeps the old results
        file.write(shape + ": " + str(round(area, 2)) + "\n")
        file.close()
        return 1
    except:
        return 0

def readHistory(filename):
    records = []
    try:
        file = open(filename, 'r')
        for line in file:
            records.append(line.strip())
        file.close()
    except:
        records = []
    return records
