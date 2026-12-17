import math
import tkinter as tk
from functions_yahia import validateInput, showResult

def circleArea(value, value_type):
    if value_type == 'diameter':
        radius = value / 2
    else:
        radius = value
    area = math.pi * radius ** 2
    return area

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

def showMainMenu():
    root = tk.Tk()
    root.geometry('500x350')
    root.title('Smart Area Calculator')
    choice = tk.StringVar()
    root.protocol('WM_DELETE_WINDOW', lambda: choice.set(''))
    label = tk.Label(root, text='Choose your shape:', font=('Times New Roman', 18, 'bold'))
    label.pack(padx=10, pady=10)
    buttonframe = tk.Frame(root, relief='groove', borderwidth=2, padx=20, pady=15)
    buttonframe.pack(padx=10, pady=10)
    CircleButton = tk.Button(buttonframe, text='Circle', font=('Arial', 10), width='20', command=lambda: choice.set('Circle'))
    CircleButton.pack(pady=10, padx=10)
    TriangleButton = tk.Button(buttonframe, text='Triangle', font=('Arial', 10), width='20',command=lambda: choice.set('Triangle'))
    TriangleButton.pack(pady=10, padx=10)
    QuadButton = tk.Button(buttonframe, text='Quadrilateral', font=('Arial', 10), width='20',command=lambda: choice.set('Quadrilateral'))
    QuadButton.pack(pady=10, padx=10)
    root.wait_variable(choice)
    shape = choice.get()
    root.destroy()
    return shape

def circleMenu():
    root = tk.Tk()
    root.title('Circle Area Calculator')
    root.geometry('750x450')
    title = tk.Label(root, text='Circle area', font=('Arial', 16))
    title.pack(pady=15)
    entryFrame = tk.Frame(root, relief='sunken', borderwidth=2, padx=20, pady=15)
    entryFrame.pack(pady=10)
    radiusLabel = tk.Label(entryFrame, text='Radius:')
    radiusLabel.grid(row=0, column=0, pady=5, sticky='e')
    radiusEntry = tk.Entry(entryFrame, width=15)
    radiusEntry.grid(row=0, column=1, pady=5)
    diameterLabel = tk.Label(entryFrame, text='Diameter:')
    diameterLabel.grid(row=1, column=0, pady=5, sticky='e')
    diameterEntry = tk.Entry(entryFrame, width=15)
    diameterEntry.grid(row=1, column=1, pady=5)
    resultLabel = tk.Label(root, text='', font=('Arial', 12))

    def calculate():
        radiusText = radiusEntry.get()
        diameterText = diameterEntry.get()

        if radiusText != '' and diameterText != '':
            resultLabel.config(text='Please enter either a radius or a diameter, not both')
            return

        if radiusText != '':
            value, valid = validateInput(radiusText)
            value_type = 'radius'
        else:
            value, valid = validateInput(diameterText)
            value_type = 'diameter'

        if valid == 0:
            resultLabel.config(text='Please enter a positive radius or diameter')
            return

        area = circleArea(value, value_type)
        resultLabel.config(text='')
        showResult('circle', area)

    calculateButton = tk.Button(root, text='Calculate', font=('Arial', 10), width=20, command=calculate)
    calculateButton.pack(pady=10)
    backButton = tk.Button(root, text='Back', font=('Arial', 10), width=20, command=root.destroy)
    backButton.pack(pady=8)
    resultLabel.pack(pady=10)
    root.mainloop()
