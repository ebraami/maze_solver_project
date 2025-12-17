import tkinter as tk

CELL_SIZE = 30

def draw_maze(canvas, maze, path=None):
    canvas.delete("all")
    rows, cols = len(maze), len(maze[0])

    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()

    offset_x = (canvas_width - cols * CELL_SIZE) // 2
    offset_y = (canvas_height - rows * CELL_SIZE) // 2

    # Draw maze
    for r in range(rows):
        for c in range(cols):
            color = "black" if maze[r][c] == 1 else "white"
            canvas.create_rectangle(
                offset_x + c * CELL_SIZE,
                offset_y + r * CELL_SIZE,
                offset_x + (c + 1) * CELL_SIZE,
                offset_y + (r + 1) * CELL_SIZE,
                fill=color,
                outline="gray"
            )

    # Draw path FIRST
    if path:
        for r, c in path:
            canvas.create_rectangle(
                offset_x + c * CELL_SIZE,
                offset_y + r * CELL_SIZE,
                offset_x + (c + 1) * CELL_SIZE,
                offset_y + (r + 1) * CELL_SIZE,
                fill="green"
            )

    # Draw start on top
    canvas.create_rectangle(
        offset_x,
        offset_y,
        offset_x + CELL_SIZE,
        offset_y + CELL_SIZE,
        fill="blue"
    )

    # Draw goal on top
    canvas.create_rectangle(
        offset_x + (cols - 1) * CELL_SIZE,
        offset_y + (rows - 1) * CELL_SIZE,
        offset_x + cols * CELL_SIZE,
        offset_y + rows * CELL_SIZE,
        fill="red"
    )
