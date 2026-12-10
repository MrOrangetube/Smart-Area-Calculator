# Smart Area Calculator

A simple desktop program that calculates the area of a shape. The user makes every choice by clicking buttons, so no numbers need to be typed on the keyboard to choose a shape.

Team project for **CSCI 101: Introduction to Computer Science**, ZC University of Science and Technology, Fall 2026 (Communications & Information Engineering Program).

## Team

- Omar Mohamed
- Yahia Morshid
- Hamza Elshafey

## What the program does

The program starts with the title **Smart Area Calculator** and asks the user to pick a shape:

| Shape | Options |
| --- | --- |
| **Circle** | Enter a radius or a diameter (a diameter is divided by 2 first) |
| **Triangle** | Two sides with the angle between them, three sides, two angles with the side between them, or two angles and a non-included side |
| **Quadrilateral** | Square, Rectangle, Rhombus or Parallelogram |

## Project status

| Part | Status |
| --- | --- |
| Main menu | Done |
| Circle window | Done |
| Triangle menu and windows | Coming soon |
| Quadrilateral menu and windows | Coming soon |
| Saving and reading history | Functions written, not connected to the GUI yet |

## Requirements

- Python 3
- tkinter (included with most Python installations; on some Linux systems install it with `sudo apt install python3-tk`)

No other packages are needed.

## How to run

1. Keep `main.py`, `gui.py` and `functions_yahia.py` in the same folder.
2. Run the main file:

```
python main.py
```

3. Click a shape in the main menu. For a circle, type a radius **or** a diameter, then click **Calculate**.

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Starting point. Shows the main menu and opens the window for the chosen shape |
| `gui.py` | The tkinter windows (`showMainMenu`, `circleMenu`) |
| `functions_yahia.py` | The calculation and helper functions |

`gui.py` imports from `functions_yahia.py`. `functions_yahia.py` must not import `gui.py`, because two files importing each other causes a circular import error.

## Functions

| Function | Inputs | Returns | Description |
| --- | --- | --- | --- |
| `showMainMenu` | none | `choice: str` | Shows the three shape buttons and returns the one clicked |
| `circleMenu` | none | none | Window with radius and diameter entries and a Calculate button |
| `circleArea` | `value: float`, `value_type: str` | `area: float` | Area of a circle from a `"radius"` or a `"diameter"` |
| `squareArea` | `side: float` | `area: float` | Area of a square |
| `rectangleArea` | `length: float`, `width: float` | `area: float` | Area of a rectangle |
| `rhombusArea` | `d1: float`, `d2: float` | `area: float` | Area of a rhombus from its diagonals |
| `parallelogramArea` | `base: float`, `height: float` | `area: float` | Area of a parallelogram |
| `validateInput` | `text: str` | `value: float`, `valid: int` | Checks that the text is a positive number (`valid` is 1 or 0) |
| `showResult` | `shape: str`, `area: float` | none | Shows the calculated area in a pop-up window |
| `saveResult` | `shape: str`, `area: float`, `filename: str` | `success: int` | Appends a result to a file (1 if saved, 0 if not) |
| `readHistory` | `filename: str` | `records: list` | Reads the saved results back from a file |

The triangle functions (`triangleMenu`, `triangleSAS`, `triangleSSS`, `triangleASA`, `triangleAAS`) and `quadrilateralMenu` are listed in the Project Design Document and will be added as they are finished.

## Input rules

- Only positive numbers are accepted (letters, minus signs and `0` are rejected).
- If both the radius and the diameter are filled in, the radius is used.
