import matplotlib.pyplot as plt
from collections import deque
import heapq
import numpy as np

maze = [
    ['S','0','1','0'],
    ['1','0','1','0'],
    ['0','0','0','G']
]

ROWS, COLS = len(maze), len(maze[0])
MOVES = [(-1,0), (1,0), (0,-1), (0,1)]

def find_pos(symbol):
    for i in range(ROWS):
        for j in range(COLS):
            if maze[i][j] == symbol:
                return i, j

def valid(x, y):
    return 0 <= x < ROWS and 0 <= y < COLS and maze[x][y] != '1'

#BFS
def bfs_maze():
    start = find_pos('S')
    goal = find_pos('G')
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        (x, y), path = queue.popleft()
        if (x, y) == goal:
            return path

        for dx, dy in MOVES:
            nx, ny = x+dx, y+dy
            if valid(nx, ny) and (nx, ny) not in visited:
                visited.add((nx, ny))
                queue.append(((nx, ny), path + [(nx, ny)]))

#DFS
def dfs_maze():
    start = find_pos('S')
    goal = find_pos('G')
    stack = [(start, [start])]
    visited = set()

    while stack:
        (x, y), path = stack.pop()
        if (x, y) == goal:
            return path

        if (x, y) not in visited:
            visited.add((x, y))
            for dx, dy in MOVES:
                nx, ny = x+dx, y+dy
                if valid(nx, ny):
                    stack.append(((nx, ny), path + [(nx, ny)]))

#A*
def manhattan(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def astar_maze():
    start = find_pos('S')
    goal = find_pos('G')
    pq = []
    heapq.heappush(pq, (0, start, [start]))
    visited = set()

    while pq:
        f, current, path = heapq.heappop(pq)

        if current == goal:
            return path

        if current not in visited:
            visited.add(current)
            for dx, dy in MOVES:
                nx, ny = current[0]+dx, current[1]+dy
                if valid(nx, ny):
                    g = len(path)
                    h = manhattan((nx, ny), goal)
                    heapq.heappush(pq, (g + 1 + h, (nx, ny), path + [(nx, ny)]))

def plot_maze_path(maze_grid, path, title, ax):
    ax.clear()
    ROWS, COLS = len(maze_grid), len(maze_grid[0])
    grid = np.zeros((ROWS, COLS))
    for r in range(ROWS):
        for c in range(COLS):
            if maze_grid[r][c] == '1':
                grid[r][c] = 1 # Wall
            elif maze_grid[r][c] == 'S':
                grid[r][c] = 0.2 # Start
            elif maze_grid[r][c] == 'G':
                grid[r][c] = 0.8 # Goal
    ax.imshow(grid, cmap='viridis', origin='upper')

    if path:
        path_y = [p[0] for p in path]
        path_x = [p[1] for p in path]
        ax.plot(path_x, path_y, color='red', linewidth=2, marker='o', markersize=6, markerfacecolor='yellow')

    start = find_pos('S')
    goal = find_pos('G')
    ax.text(start[1], start[0], 'S', ha='center', va='center', color='black', fontsize=12, fontweight='bold')
    ax.text(goal[1], goal[0], 'G', ha='center', va='center', color='black', fontsize=12, fontweight='bold')

    ax.set_xticks(np.arange(-.5, COLS, 1), minor=True)
    ax.set_yticks(np.arange(-.5, ROWS, 1), minor=True)
    ax.grid(which="minor", color="black", linestyle='-', linewidth=1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(title)

# Execute maze solving functions
bfs_path = bfs_maze()
dfs_path = dfs_maze()
astar_path = astar_maze()

print("BFS Path:", bfs_path)
print("DFS Path:", dfs_path)
print("A* Path:", astar_path)

# Plotting the results
fig, axes = plt.subplots(1, 3, figsize=(15, 5))

plot_maze_path(maze, bfs_path, "BFS Path", axes[0])
plot_maze_path(maze, dfs_path, "DFS Path", axes[1])
plot_maze_path(maze, astar_path, "A* Path", axes[2])

plt.tight_layout()
plt.show()