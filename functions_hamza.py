import math
import tkinter as tk
from functions_yahia import validateInput, showResult

def triangleSAS(a: float, b: float, angle_C: float) -> float:
    if a <= 0 or b <= 0 or not (0 < angle_C < 180):
        return 0.0
    return 0.5 * a * b * math.sin(math.radians(angle_C))

def triangleSSS(a: float, b: float, c: float) -> float:
    if a <= 0 or b <= 0 or c <= 0:
        return 0.0
    if a + b <= c or a + c <= b or b + c <= a:
        return 0.0
    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

def triangleASA(angle_A: float, angle_B: float, side_c: float) -> float:
    if side_c <= 0 or angle_A <= 0 or angle_B <= 0 or angle_A + angle_B >= 180:
        return 0.0
    angle_C = 180 - angle_A - angle_B
    sinA = math.sin(math.radians(angle_A))
    sinB = math.sin(math.radians(angle_B))
    sinC = math.sin(math.radians(angle_C))
    return (side_c ** 2) * sinA * sinB / (2 * sinC)


def triangleAAS(angle_A: float, angle_B: float, side_a: float) -> float:
    if side_a <= 0 or angle_A <= 0 or angle_B <= 0 or angle_A + angle_B >= 180:
        return 0.0
    angle_C = 180 - angle_A - angle_B
    sinA = math.sin(math.radians(angle_A))
    sinB = math.sin(math.radians(angle_B))
    sinC = math.sin(math.radians(angle_C))

    return (side_a ** 2) * sinB * sinC / (2 * sinA)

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
        names = ['Side a:', 'Side b:', 'Angle C between them (in degrees):']
    elif option == 'SSS':
        names = ['Side a:', 'Side b:', 'Side c:']
    elif option == 'ASA':
        names = ['Angle A (in degrees):', 'Angle B (in degrees):', 'Side c between them:']
    else:
        names = ['Angle A (in degrees):', 'Angle B (in degrees):', 'Side a opposite angle A:']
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
                resultLabel.config(text='Please enter a positive number in every box')
                return
            values.append(value)

        if option == 'SAS':
            if values[2] >= 180:
                resultLabel.config(text='The angle must be less than 180 degrees')
                return
            area = triangleSAS(values[0], values[1], values[2])
        elif option == 'SSS':
            a = values[0]
            b = values[1]
            c = values[2]
            if a+b<=c or a+c<=b or b+c<=a:
                resultLabel.config(text='These sides cannot make a triangle')
                return
            area = triangleSSS(a,b,c)
        elif option == 'ASA':
            if values[0] + values[1] >= 180:
                resultLabel.config(text='The two angles must add up to less than 180 degrees')
                return
            area = triangleASA(values[0], values[1], values[2])
        else:
            if values[0] + values[1] >= 180:
                resultLabel.config(text='The two angles must add up to less than 180 degrees')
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
