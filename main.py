import tkinter as tk
from maze_generator import generate_maze
from bfs_solver import bfs
from gui import draw_maze

ROWS, COLS = 10, 10

maze = generate_maze(ROWS, COLS)

root = tk.Tk()
root.title("Maze Solver using BFS")
root.geometry("600x600")
root.resizable(True, True)

# Title
tk.Label(
    root,
    text="Maze Solver using Breadth-First Search",
    font=("Arial", 14, "bold")
).pack(pady=5)

canvas = tk.Canvas(root, bg="white")
canvas.pack(fill="both", expand=True)

def redraw(event=None):
    draw_maze(canvas, maze)

def new_maze():
    global maze
    maze = generate_maze(ROWS, COLS)
    draw_maze(canvas, maze)

def solve_maze():
    path = bfs(maze, (0, 0), (ROWS - 1, COLS - 1))
    draw_maze(canvas, maze, path)

def clear_path():
    draw_maze(canvas, maze)

canvas.bind("<Configure>", redraw)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=5)

tk.Button(btn_frame, text="New Maze", width=12, command=new_maze).pack(side="left", padx=5)
tk.Button(btn_frame, text="Solve (BFS)", width=12, command=solve_maze).pack(side="left", padx=5)
tk.Button(btn_frame, text="Clear Path", width=12, command=clear_path).pack(side="left", padx=5)

tk.Label(
    root,
    text="Blue: Start   Red: Goal   Green: Path   Black: Wall",
    font=("Arial", 10)
).pack(pady=5)

draw_maze(canvas, maze)
root.mainloop()
