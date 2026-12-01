import time
from collections import deque       #deque allows popping from front quickly


def create_grid_5x5():
    rows, cols = 5, 5

    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    coords = []

    for r in range(1, 3):
        for c in range(1, 3):
            coords.append((r, c))

    for r, c in coords:
        grid[r][c] = 1

    grid[0][0] = 'S'
    grid[4][4] = 'C'

    return grid


def create_grid_10x10():
    rows, cols = 10, 10

    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    coords = []

    for r in range(1, 3):
        for c in range(1, 3):
            coords.append((r, c))

    for r in range(5, 7):
        for c in range(4, 8):
            coords.append((r, c))

    for r in range(3, 5):
        for c in range(6, 8):
            coords.append((r, c))

    for r in range(7, 10):
        for c in range(1, 3):
            coords.append((r, c))

    for r, c in coords:
        grid[r][c] = 1

    grid[0][0] = 'S'
    grid[9][9] = 'C'

    return grid


def create_grid_50x50():
    rows, cols = 50, 50

    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    coords = []

    for r in range(3, 12):
        for c in range(5, 9):
            coords.append((r, c))

    for r in range(2, 8):
        for c in range(17, 25):
            coords.append((r, c))

    for r in range(10, 18):
        for c in range(35, 42):
            coords.append((r, c))

    for r in range(18, 27):
        for c in range(3, 10):
            coords.append((r, c))

    for r in range(20, 29):
        for c in range(19, 27):
            coords.append((r, c))

    for r in range(25, 34):
        for c in range(38, 45):
            coords.append((r, c))

    for r in range(35, 43):
        for c in range(10, 17):
            coords.append((r, c))

    for r in range(38, 46):
        for c in range(25, 33):
            coords.append((r, c))

    for r in range(13, 17):
        for c in range(14, 18):
            coords.append((r, c))

    for r in range(32, 36):
        for c in range(5, 9):
            coords.append((r, c))

    for r, c in coords:
        grid[r][c] = 1

    grid[0][0] = 'S'
    grid[49][49] = 'C'

    return grid

def print_grid(grid):
    for row in grid:
        print(*(str(cell) for cell in row))

def find_cell(grid, label):
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == label:
                return (r, c)
    raise ValueError(f"No '{label}' found")

def valid_moves(current_pos, grid):
    rows = len(grid)
    cols = len(grid[0])
    r, c = current_pos

    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),
        (-1, -1), (-1, 1), (1, -1), (1, 1),
    ]

    possible_moves = []

    for r_change, c_change in directions:
        new_r, new_c = r + r_change, c + c_change

        if 0 <= new_r < rows and 0 <= new_c < cols:
            if grid[new_r][new_c] != 1:
                possible_moves.append((new_r, new_c))

    return possible_moves

def print_path(grid, path):
    display = [[str(cell) for cell in row] for row in grid]
    for r, c in path[1:-1]:
        display[r][c] = '*'
    for row in display:
        print(*row)

def bfs(grid, max_steps=None, stats=None):
    start, goal = find_cell(grid, 'S'), find_cell(grid, 'C')

    if max_steps is None:
        max_steps = len(grid) * 2

    t0 = time.perf_counter()
    nodes_expanded = 0

    def record(path):
        if stats is not None:
            stats["nodes_expanded"] = nodes_expanded
            stats["path_length"] = None if path is None else len(path) - 1
            stats["runtime_sec"] = time.perf_counter() - t0


    queue = deque([(start, 0)])
    visited = {start}
    came_from = {}

    while queue:
        current, steps = queue.popleft()
        nodes_expanded += 1

        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            record(path)
            return path

        if steps >= max_steps:
            continue

        for nxt in valid_moves(current, grid):
            if nxt not in visited:
                visited.add(nxt)
                came_from[nxt] = current
                queue.append((nxt, steps + 1))

    record(None)
    return None

def dfs(grid, max_steps=None, stats=None):
    start, goal = find_cell(grid, 'S'), find_cell(grid, 'C')

    if max_steps is None:
        max_steps = len(grid) * 2

    t0 = time.perf_counter()
    nodes_expanded = 0

    def record(path):
        if stats is not None:
            stats["nodes_expanded"] = nodes_expanded
            stats["path_length"] = None if path is None else len(path) - 1
            stats["runtime_sec"] = time.perf_counter() - t0


    stack = [(start, 0)]

    best_steps = {start: 0}
    came_from = {}


    while stack:
        current, steps = stack.pop()

        if steps > best_steps[current]:
            continue
        nodes_expanded += 1

        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            record(path)
            return path

        if steps >= max_steps:
            continue

        for nxt in valid_moves(current, grid):
            if steps + 1 < best_steps.get(nxt, float("inf")):
                best_steps[nxt] = steps + 1
                came_from[nxt] = current
                stack.append((nxt, steps + 1))

    record(None)
    return None

def run_all(search, name):
    for make_grid in (create_grid_5x5, create_grid_10x10, create_grid_50x50):
        grid = make_grid()
        print(f"{make_grid.__name__}: {len(grid)}x{len(grid[0])}  ({name})")
        print_grid(grid)
        print("Start:", find_cell(grid, 'S'), "Goal:", find_cell(grid, 'C'))

        stats = {}
        path = search(grid, stats=stats)

        if path is None:
            print(f"That boy Remy can't reach the goal within {len(grid) * 2} steps...")
        else:
            print()
            print("Remy's total path (* = steps taken): ")
            print_path(grid, path)
            print(f"Steps: {len(path) - 1}")
            print(f"Cells Explored: {stats['nodes_expanded']}")
            print(f"Runtime: {stats['runtime_sec'] * 1000:.3f} ms")
        print()

if __name__ == "__main__":
    while True:
        print("=== Remy's Brute Force Menu ===")
        print("1. Breadth-First Search (BFS)")
        print("2. Depth-First Search (DFS)")
        print("3. Exit")
        choice = input("Pick an option (1-3): ").strip()
        print()

        if choice == "1":
            run_all(bfs, "BFS")
        elif choice == "2":
            run_all(dfs, "DFS")
        elif choice == "3":
            print("Bye, bozo!")
            break
        else:
            print("Please enter 1, 2, or 3.\n")