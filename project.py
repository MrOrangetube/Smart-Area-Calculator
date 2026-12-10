import math

def circleArea(value, value_type):
    if value_type == "diameter":              # if the user gave the diameter...
        radius = value / 2                    # ...divide it by 2 to get the radius
    else:                                     # otherwise the user already gave the radius
        radius = value                        # so use it as it is
    area = math.pi * radius ** 2              # area of a circle = pi * r^2
    return area

def squareArea(side):
    area = side * side                        # area = side * side
    return area

def rectangleArea(length, width):
    area = length * width                     # area = length * width
    return area

def rhombusArea(d1, d2):
    area = (d1 * d2) / 2
    return area

def parallelogramArea(base, height):
    area = base * height
    return area

def showResult(shape, area):
    message = "The area of the " + shape + " is " + str(round(area, 2)) + " square units."
    messagebox.showinfo("Result", message)

def validateInput(text):
    if text == None:                          # None means the user pressed "Cancel"
        return 0, 0
    text = text.strip()                       # remove spaces from the start and end
    dots = 0                                  # counter for decimal points
    digits = 0                                # counter for digits
    for ch in text:                           # check the text one character at a time
        if ch == ".":
            dots = dots + 1                   # count the dot
        elif ch in "0123456789":
            digits = digits + 1               # count the digit
        else:
            return 0, 0                       # any other character (letter, minus sign...) = invalid
    if dots > 1 or digits == 0:               # "1.2.3" or "." or "" are not numbers
        return 0, 0
    value = float(text)                       # now it is safe to convert the text to a number
    if value <= 0:                            # a length or angle must be positive
        return 0, 0
    return value, 1

def readHistory(filename):
    records = []                              # empty list that will hold the saved lines
    try:
        file = open(filename, "r")            # "r" = read
        for line in file:                     # go through the file line by line
            records.append(line.strip())      # add the line (without "\n") to the list
        file.close()
    except:                                   # the file does not exist yet (nothing saved)
        records = []
    return records

