import tkinter as tk
def showMainMenu():
    root = tk.Tk()
    root.geometry('600x450')
    root.title('Smart Area Calculator')
    choice = tk.StringVar()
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
    root.geometry('600x450')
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
        try:
            if radiusText != '':
                area = circleArea(float(radiusText), 'radius')
            elif diameterText != '':
                area = circleArea(float(diameterText), 'diameter')
            else:
                resultLabel.config(text='Enter a radius or a diameter')
                return
            resultLabel.config(text='Area = ' + str(round(area, 2)))
        except ValueError:
            resultLabel.config(text='Please enter a valid number')
    calculateButton = tk.Button(root, text='Calculate', width=20,
                                command=calculate)
    calculateButton.pack(pady=10)
    backButton = tk.Button(root, text='Back', font=('Arial', 10), width=20, command=root.destroy)
    backButton.pack(pady=8)
    resultLabel.pack(pady=10)
    root.mainloop()

def triangleMenu():
    root = tk.Tk()
    root.geometry('750x450')
    root.title('Triangle Area Calculator')
    choice = tk.StringVar()
    root.protocol('WM_DELETE_WINDOW', lambda: choice.set(''))
    label = tk.Label(root, text='Choose your triangle case:', font=('Times New Roman', 18, 'bold'))
    label.pack(padx=10, pady=10)
    buttonframe = tk.Frame(root, relief='sunken', borderwidth=2, padx=20, pady=15)
    buttonframe.pack(padx=10, pady=10)
    SASButton = tk.Button(buttonframe, text='Two sides with the angle between them', font=('Arial', 10), width=36, command=lambda: choice.set('SAS'))
    SASButton.pack(pady=10, padx=10)
    SSSButton = tk.Button(buttonframe, text='Three sides', font=('Arial', 10), width=36, command=lambda: choice.set('SSS'))
    SSSButton.pack(pady=10, padx=10)
    ASAButton = tk.Button(buttonframe, text='Two angles with the side between them', font=('Arial', 10), width=36, command=lambda: choice.set('ASA'))
    ASAButton.pack(pady=10, padx=10)
    AASButton = tk.Button(buttonframe, text='Two angles and a non-included side', font=('Arial', 10), width=36, command=lambda: choice.set('AAS'))
    AASButton.pack(pady=10, padx=10)
    backButton = tk.Button(root, text='Back', font=('Arial', 10), width=20, command=lambda: choice.set(''))
    backButton.pack(pady=8)
    root.wait_variable(choice)
    option = choice.get()

    if option == '':
        root.destroy()
        return

    for widget in root.winfo_children():
        widget.destroy()

    if option == 'SAS':
        names = ['Side a:', 'Side b:', 'Angle C between them (degrees):']
    elif option == 'SSS':
        names = ['Side a:', 'Side b:', 'Side c:']
    elif option == 'ASA':
        names = ['Angle A (degrees):', 'Angle B (degrees):', 'Side c between them:']
    else:
        names = ['Angle A (degrees):', 'Angle B (degrees):', 'Side a opposite angle A:']

    title = tk.Label(root, text='Triangle (' + option + ')', font=('Times New Roman', 18, 'bold'))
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

        if option == 'SAS':
            if values[2] >= 180:
                resultLabel.config(text='The angle must be less than 180')
                return
            area = triangleSAS(values[0], values[1], values[2])
        elif option == 'SSS':
            a = values[0]
            b = values[1]
            c = values[2]
            if a + b <= c or a + c <= b or b + c <= a:
                resultLabel.config(text='These sides cannot make a triangle')
                return
            area = triangleSSS(a, b, c)
        elif option == 'ASA':
            if values[0] + values[1] >= 180:
                resultLabel.config(text='The two angles must add up to less than 180')
                return
            area = triangleASA(values[0], values[1], values[2])
        else:
            if values[0] + values[1] >= 180:
                resultLabel.config(text='The two angles must add up to less than 180')
                return
            area = triangleAAS(values[0], values[1], values[2])

        resultLabel.config(text='')
        showResult('triangle', area)

    calculateButton = tk.Button(root, text='Calculate', font=('Arial', 10), width=20, command=calculate)
    calculateButton.pack(pady=10)
    backButton = tk.Button(root, text='Back', font=('Arial', 10), width=20, command=root.destroy)
    backButton.pack(pady=8)
    resultLabel.pack(pady=5)
    root.mainloop()

def quadrilateralMenu():
    root = tk.Tk()
    root.geometry('750x450')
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