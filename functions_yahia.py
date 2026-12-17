import tkinter as tk
from tkinter import messagebox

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
        file = open(filename, 'a')
        file.write(shape + ': ' + str(round(area, 2)) + '\n')
        file.close()
        return 1
    except:
        return 0

def quadrilateralMenu():
    root = tk.Tk()
    root.geometry('750x500')
    root.title('Quadrilateral Area Calculator')
    choice = tk.StringVar()
    root.protocol('WM_DELETE_WINDOW', lambda: choice.set(''))
    label = tk.Label(root, text='Choose your quadrilateral:', font=('Times New Roman', 18, 'bold'))
    label.pack(padx=10, pady=10)
    buttonframe = tk.Frame(root, relief='sunken', borderwidth=2, padx=20, pady=15)
    buttonframe.pack(padx=10, pady=10)
    SquareButton = tk.Button(buttonframe, text='Square', font=('Arial', 10), width=30, command=lambda: choice.set('Square'))
    SquareButton.pack(pady=10, padx=10)
    RectangleButton = tk.Button(buttonframe, text='Rectangle', font=('Arial', 10), width=30, command=lambda: choice.set('Rectangle'))
    RectangleButton.pack(pady=10, padx=10)
    RhombusButton = tk.Button(buttonframe, text='Rhombus', font=('Arial', 10), width=30, command=lambda: choice.set('Rhombus'))
    RhombusButton.pack(pady=10, padx=10)
    ParallelogramButton = tk.Button(buttonframe, text='Parallelogram', font=('Arial', 10), width=30, command=lambda: choice.set('Parallelogram'))
    ParallelogramButton.pack(pady=10, padx=10)
    backButton = tk.Button(root, text='Back', font=('Arial', 10), width=20, command=lambda: choice.set(''))
    backButton.pack(pady=8)
    root.wait_variable(choice)
    option = choice.get()

    if option == '':
        root.destroy()
        return

    for widget in root.winfo_children():
        widget.destroy()

    if option == 'Square':
        names = ['Side:']
    elif option == 'Rectangle':
        names = ['Length:', 'Width:']
    elif option == 'Rhombus':
        names = ['Diagonal 1:', 'Diagonal 2:']
    else:
        names = ['Base:', 'Perpendicular height:']
    title = tk.Label(root, text=option, font=('Times New Roman', 18, 'bold'))
    title.pack(pady=15)
    entryFrame = tk.Frame(root, relief='sunken', borderwidth=2, padx=20, pady=15)
    entryFrame.pack(pady=10)
    entries = []
    row = 0
    for name in names:
        nameLabel = tk.Label(entryFrame, text=name)
        nameLabel.grid(row=row, column=0, pady=5, sticky='e')
        entry = tk.Entry(entryFrame, width=15)
        entry.grid(row=row, column=1, pady=5)
        entries.append(entry)
        row = row + 1
    resultLabel = tk.Label(root, text='', font=('Arial', 11))

    def calculate():
        values = []
        for entry in entries:
            value, valid = validateInput(entry.get())
            if valid == 0:
                resultLabel.config(text='Enter a positive number in every box')
                return
            values.append(value)

        if option == 'Square':
            area = squareArea(values[0])
        elif option == 'Rectangle':
            area = rectangleArea(values[0], values[1])
        elif option == 'Rhombus':
            area = rhombusArea(values[0], values[1])
        else:
            area = parallelogramArea(values[0], values[1])
        resultLabel.config(text='')
        showResult(option.lower(), area)
    calculateButton = tk.Button(root, text='Calculate', font=('Arial', 10), width=20, command=calculate)
    calculateButton.pack(pady=10)
    backButton = tk.Button(root, text='Back', font=('Arial', 10), width=20, command=root.destroy)
    backButton.pack(pady=5)
    resultLabel.pack(pady=5)
    root.mainloop()
