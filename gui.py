import tkinter as tk
def showMainMenu():
    root = tk.Tk()
    root.geometry("500x350")
    root.title("Smart Area Calculator")
    choice = tk.StringVar()
    root.protocol("WM_DELETE_WINDOW", lambda: choice.set(""))
    label = tk.Label(root, text="Choose your shape:", font=("Times New Roman", 18, "bold"))
    label.pack(padx=10, pady=10)
    buttonframe = tk.Frame(root, relief="groove", borderwidth=2, padx=20, pady=15)
    buttonframe.columnconfigure(0, weight=3)
    buttonframe.columnconfigure(1, weight=3)
    buttonframe.columnconfigure(2, weight=3)
    buttonframe.pack(padx=10, pady=10)
    CircleButton = tk.Button(buttonframe, text='Circle', font=("Arial", 10), width='20', command=lambda: choice.set('Circle'))
    CircleButton.pack(pady=10, padx=10)
    TriangleButton = tk.Button(buttonframe, text='Triangle', font=("Arial", 10), width='20',command=lambda: choice.set('Triangle'))
    TriangleButton.pack(pady=10, padx=10)
    QuadButton = tk.Button(buttonframe, text='Quadrilateral', font=("Arial", 10), width='20',command=lambda: choice.set('Quadrilateral'))
    QuadButton.pack(pady=10, padx=10)
    root.wait_variable(choice)
    shape = choice.get()
    root.destroy()
    return shape


def circleMenu():
    root = tk.Tk()
    root.title("Circle Area Calculator")
    root.geometry("500x350")
    title = tk.Label(root, text="Circle area", font=("Arial", 16))
    title.pack(pady=15)
    entryFrame = tk.Frame(root, relief="groove", borderwidth=2, padx=20, pady=15)
    entryFrame.pack(pady=10)
    radiusLabel = tk.Label(entryFrame, text="Radius:")
    radiusLabel.grid(row=0, column=0, pady=5, sticky="e")
    radiusEntry = tk.Entry(entryFrame, width=15)
    radiusEntry.grid(row=0, column=1, pady=5)
    diameterLabel = tk.Label(entryFrame, text="Diameter:")
    diameterLabel.grid(row=1, column=0, pady=5, sticky="e")
    diameterEntry = tk.Entry(entryFrame, width=15)
    diameterEntry.grid(row=1, column=1, pady=5)
    resultLabel = tk.Label(root, text="", font=("Arial", 12))

    def calculate():
        radiusText = radiusEntry.get()
        diameterText = diameterEntry.get()
        try:
            if radiusText != "":
                area = circleArea(float(radiusText), "radius")
            elif diameterText != "":
                area = circleArea(float(diameterText), "diameter")
            else:
                resultLabel.config(text="Enter a radius or a diameter")
                return
            resultLabel.config(text="Area = " + str(round(area, 2)))
        except ValueError:
            resultLabel.config(text="Please enter a valid number")
    calculateButton = tk.Button(root, text="Calculate", width=20,
                                command=calculate)
    calculateButton.pack(pady=10)
    resultLabel.pack(pady=10)
    root.mainloop()
