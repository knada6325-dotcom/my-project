import tkinter as tk
from tkinter import colorchooser, filedialog

# إنشاء نافذة
root = tk.Tk()
root.title("Simple Drawing App")
root.geometry("800x600")
root.resizable(False, False)

# Canvas للرسم
canvas = tk.Canvas(root, bg="white", width=600, height=500)
canvas.pack(side="right", padx=10, pady=10)

# أدوات التحكم
tool_frame = tk.Frame(root, padx=10, pady=10)
tool_frame.pack(side="left", fill="y")

current_color = "black"
brush_size = 5
strokes = []

# اختيار اللون
def choose_color():
    global current_color
    color = colorchooser.askcolor()[1]
    if color:
        current_color = color

# تغيير حجم الفرشاة
def change_brush_size(size):
    global brush_size
    brush_size = size

# مسح كل الرسم
def clear_canvas():
    canvas.delete("all")
    strokes.clear()

# Undo
def undo():
    if strokes:
        last = strokes.pop()
        for item in last:
            canvas.delete(item)

# الرسم بالماوس
current_stroke = []

def start_draw(event):
    global current_stroke
    current_stroke = []
    draw(event)

def draw(event):
    x, y = event.x, event.y
    oval = canvas.create_oval(
        x - brush_size, y - brush_size,
        x + brush_size, y + brush_size,
        fill=current_color, outline=current_color
    )
    current_stroke.append(oval)

def end_draw(event):
    if current_stroke:
        strokes.append(current_stroke)

canvas.bind("<ButtonPress-1>", start_draw)
canvas.bind("<B1-Motion>", draw)
canvas.bind("<ButtonRelease-1>", end_draw)

# أزرار التحكم
tk.Button(tool_frame, text="Choose Color", width=15, command=choose_color).pack(pady=5)

tk.Button(tool_frame, text="Small Brush", width=15,
          command=lambda: change_brush_size(3)).pack(pady=5)
tk.Button(tool_frame, text="Medium Brush", width=15,
          command=lambda: change_brush_size(5)).pack(pady=5)
tk.Button(tool_frame, text="Large Brush", width=15,
          command=lambda: change_brush_size(10)).pack(pady=5)

tk.Button(tool_frame, text="Undo", width=15, command=undo).pack(pady=5)
tk.Button(tool_frame, text="Clear", width=15, command=clear_canvas).pack(pady=5)

# حفظ الرسمة (PostScript)
def save_drawing():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".ps",
        filetypes=[("PostScript File", "*.ps")]
    )
    if file_path:
        canvas.postscript(file=file_path)

tk.Button(tool_frame, text="Save", width=15, command=save_drawing).pack(pady=5)

root.mainloop()