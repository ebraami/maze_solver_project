import random
from collections import deque

def is_solvable(maze, start, goal):
    rows, cols = len(maze), len(maze[0])
    queue = deque([start])
    visited = set([start])

    while queue:
        r, c = queue.popleft()
        if (r, c) == goal:
            return True

        for dr, dc in [(0,1), (1,0), (0,-1), (-1,0)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if maze[nr][nc] == 0 and (nr, nc) not in visited:
                    visited.add((nr, nc))
                    queue.append((nr, nc))
    return False


def generate_maze(rows, cols, obstacle_ratio=0.3):
    start = (0, 0)
    goal = (rows - 1, cols - 1)

    while True:
        maze = [[0 for _ in range(cols)] for _ in range(rows)]

        for r in range(rows):
            for c in range(cols):
                if random.random() < obstacle_ratio:
                    maze[r][c] = 1

        maze[start[0]][start[1]] = 0
        maze[goal[0]][goal[1]] = 0

        if is_solvable(maze, start, goal):
            return maze
