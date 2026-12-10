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
| **Circle** | Enter a radius or a diameter |
| **Triangle** | Two sides with the angle between them, three sides, two angles with the side between them, or two angles and a non-included side |
| **Quadrilateral** | Square, Rectangle, Rhombus or Parallelogram |

## Requirements

- Python 3
- tkinter (included with most Python installations; on some Linux systems install it with `sudo apt install python3-tk`)

No other packages are needed.

## How to run

- Run the main file:

```
python main.py
```

3. Click a shape in the main menu. For a circle, type a radius **or** a diameter, then click **Calculate**.

## Input rules

- Only positive numbers are accepted (letters, minus signs and `0` are rejected).
- If both the radius and the diameter are filled in, the radius is used.
