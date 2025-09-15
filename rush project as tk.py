import tkinter as tk
import random
import time

# Global settings
WIDTH = 800
HEIGHT = 400
NUM_BARS = 50
BAR_COLOR = "skyblue"
HIGHLIGHT_COLOR = "red"

def generate_array():
    return [random.randint(10, HEIGHT - 20) for _ in range(NUM_BARS)]

def draw_bars(canvas, arr, highlight=[]):
    canvas.delete("all")
    bar_width = WIDTH // NUM_BARS
    for i, val in enumerate(arr):
        x0 = i * bar_width
        y0 = HEIGHT - val
        x1 = (i + 1) * bar_width
        y1 = HEIGHT
        color = HIGHLIGHT_COLOR if i in highlight else BAR_COLOR
        canvas.create_rectangle(x0, y0, x1, y1, fill=color, outline="")
    root.update_idletasks()

def bubble_sort(canvas, arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            draw_bars(canvas, arr, [j, j+1])
            time.sleep(0.01)
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    draw_bars(canvas, arr)

def insertion_sort(canvas, arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            draw_bars(canvas, arr, [j, j+1])
            time.sleep(0.01)
        arr[j + 1] = key
    draw_bars(canvas, arr)

def selection_sort(canvas, arr):
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            draw_bars(canvas, arr, [i, j])
            time.sleep(0.01)
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    draw_bars(canvas, arr)

def start_sort(algo):
    global arr
    arr = generate_array()
    draw_bars(canvas, arr)
    if algo == "bubble":
        bubble_sort(canvas, arr)
    elif algo == "insertion":
        insertion_sort(canvas, arr)
    elif algo == "selection":
        selection_sort(canvas, arr)

# Tkinter setup
root = tk.Tk()
root.title("Sorting Visualizer (Tkinter)")

canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="white")
canvas.pack(pady=20)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Bubble Sort", command=lambda: start_sort("bubble")).pack(side="left", padx=10)
tk.Button(frame, text="Insertion Sort", command=lambda: start_sort("insertion")).pack(side="left", padx=10)
tk.Button(frame, text="Selection Sort", command=lambda: start_sort("selection")).pack(side="left", padx=10)

arr = generate_array()
draw_bars(canvas, arr)

root.mainloop()
