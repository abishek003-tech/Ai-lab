from collections import deque
import heapq
GOAL_STATE = ((1,2,3),
              (4,5,6),
              (7,8,0))

MOVES = [(-1,0),(1,0),(0,-1),(0,1)]

def find_zero(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def swap(state, x1, y1, x2, y2):
    state = [list(row) for row in state]
    state[x1][y1], state[x2][y2] = state[x2][y2], state[x1][y1]
    return tuple(tuple(row) for row in state)

def get_neighbors(state):
    neighbors = []
    x, y = find_zero(state)
    for dx, dy in MOVES:
        nx, ny = x + dx, y + dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            neighbors.append(swap(state, x, y, nx, ny))
    return neighbors

#BFS
def bfs_8puzzle(start):
    queue = deque([(start, [])])
    visited = set([start])

    while queue:
        state, path = queue.popleft()
        if state == GOAL_STATE:
            return path + [state]

        for neighbor in get_neighbors(state):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path + [state]))

#DFS
def dfs_8puzzle(start):
    stack = [(start, [])]
    visited = set()

    while stack:
        state, path = stack.pop()
        if state == GOAL_STATE:
            return path + [state]

        if state not in visited:
            visited.add(state)
            for neighbor in get_neighbors(state):
                stack.append((neighbor, path + [state]))

#A*
def heuristic(state):
    dist = 0
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            if val != 0:
                x, y = divmod(val-1, 3)
                dist += abs(i-x) + abs(j-y)
    return dist

def astar_8puzzle(start):
    pq = []
    heapq.heappush(pq, (heuristic(start), 0, start, []))
    visited = set()

    while pq:
        f, g, state, path = heapq.heappop(pq)


        if state == GOAL_STATE:
            return path + [state]

        if state not in visited:
            visited.add(state)
            for neighbor in get_neighbors(state):
                heapq.heappush(pq,
                    (g + 1 + heuristic(neighbor), g + 1, neighbor, path + [state]))

start_state = ((1,2,3),  (4,0,6), (7,5,8))
solution = astar_8puzzle(start_state)

if solution:
    print("Steps:", len(solution)-1)
    for step in solution:
        print(step)
else:
    print("No solution found.")

import matplotlib.pyplot as plt
import numpy as np

def plot_8_puzzle_state(ax, state, title):
    ax.clear()
    board = np.array(state)
    ax.imshow(np.zeros((3, 3)), cmap='Greys', origin='upper')
    ax.set_xticks(np.arange(-.5, 3, 1), minor=True)
    ax.set_yticks(np.arange(-.5, 3, 1), minor=True)
    ax.grid(which="minor", color="black", linestyle='-', linewidth=2)
    ax.set_xticks([])
    ax.set_yticks([])

    for i in range(3):
        for j in range(3):
            if board[i, j] != 0:
                ax.text(j, i, str(board[i, j]), ha='center', va='center', color='black', fontsize=20)
            else:
                ax.text(j, i, '', ha='center', va='center', color='black', fontsize=20) # For the blank space
    ax.set_title(title)
    

# Module-level visualization: save and show solution steps if available
if solution:
    num_steps = len(solution)
    fig, axes = plt.subplots(1, num_steps, figsize=(4 * num_steps, 4))

    if num_steps == 1: # Handle case with a single step gracefully
        axes = [axes]

    for i, state in enumerate(solution):
        plot_8_puzzle_state(axes[i], state, f"Step {i}")

    plt.suptitle("8-Puzzle Solution Steps", fontsize=16)
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    out_png = "8puzzle_solution.png"
    fig.savefig(out_png)
    print(f"Saved visualization to {out_png}")
    plt.show()
else:
    print("No solution found to visualize.")
