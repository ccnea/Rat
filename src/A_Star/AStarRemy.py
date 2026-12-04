import heapq    # Required for A* implementation
import time     # Required for runtime statistics

def create_grid_10x10():  # Function to make our 10x10 grid
    # The birth of our obstacle-less grid
    rows, cols = 10, 10
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # Empty list to store our obstacle tiles
    coords = []
 
    # Setting all of our obstacle coordinates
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

    # Setting our start (S) and finish (C, the cheese!)
    grid[0][0] = 'S'
    grid[9][9] = 'C'
 
    return grid
 
def create_grid_5x5(): # Function for our 5x5 grid
    # Birth of our blank 5x5 grid
    rows, cols = 5, 5
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # Empty list to store our obstacle tiles
    coords = []
 
    # Building our obstacles
    for r in range(1, 3):
        for c in range(1, 3):
            coords.append((r, c))
 
    for r, c in coords:
        grid[r][c] = 1
 
    # Setting start + end point
    grid[0][0] = 'S'
    grid[4][4] = 'C'
 
    return grid
 
def create_grid_50x50(): # Function for our 50x50 grid
    # Birth of our blank 50x50 grid
    rows, cols = 50, 50
    grid = [[0 for _ in range(cols)] for _ in range(rows)]

    # Empty list to store our obstacle tiles
    coords = []
 
    # Building our obstacles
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
 
    # Setting start + end points
    grid[0][0] = 'S'
    grid[49][49] = 'C'
 
    return grid


def print_grid(grid): # Function to (you guessed it) print our grid!
    for row in grid:
        print(*(str(cell) for cell in row))
 
def find_cell(grid, label):
    # Function to find a specific cell
    # Used so that Remy knows his start + endpoint
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell == label:
                return (r, c)
    raise ValueError(f"No '{label}' found") # Raises ValueError if goal does not exist

def valid_moves(current_pos, grid): # Function to determine Remy's legal moves
    # Determine size of grid + find Remy's position
    rows = len(grid)
    cols = len(grid[0])
    r, c = current_pos
 
    # List of valid directions, includes diagonals
    directions = [
        (-1, 0), (1, 0), (0, -1), (0, 1),
        (-1, -1), (-1, 1), (1, -1), (1, 1),
    ]
 
    # List of all possible moves
    possible_moves = []
 
    # Iterate through all valid directions
    for r_change, c_change in directions:
        # New row / column selected for chosen direction
        new_r, new_c = r + r_change, c + c_change

        # Adds new move to the list of possible moves if the move is both:
        # Within the boundary and not colliding with an obstacle
        if 0 <= new_r < rows and 0 <= new_c < cols:
            if grid[new_r][new_c] != 1:
                possible_moves.append((new_r, new_c))
 
    # Returns list of all valid moves
    return possible_moves

# Function to find the Chebyshev distance between two cells on the grid
# Finds the horizontal + vertical distance from the goal, using Remy's current position
# Returns the larger value
def heuristic(pos, goal):
    return max(abs(pos[0] - goal[0]), abs(pos[1] - goal[1]))

# Function to make Remy move through the grid
def traverse_grid(grid, max_steps=None, stats=None):
    # Set your start + finish cells
    start, goal = find_cell(grid, 'S'), find_cell(grid, 'C')

    # Set a max number of steps to streamline output
    if max_steps is None:
        max_steps = len(grid) * 2

    # Used to track runtime + number of cells explored
    t0 = time.perf_counter()
    nodes_expanded = 0
 
    # Tracks Remy's pathing statistics as he traverses the grid
    def record(path):
        if stats is not None:
            stats["nodes_expanded"] = nodes_expanded
            stats["path_length"] = None if path is None else len(path) - 1
            stats["runtime_sec"] = time.perf_counter() - t0

    # Tiebreaker so that the heap never has to compare cells directly if two entries have the same priority
    counter = 0

    # Priority queue (min-heap) of cells to explore
    # Each entry is (f, h, counter, cell):
    # f = g + h, the estimated total cost through this cell
    # h = heuristic estimate from this cell to the goal (break f ties)
    # counter = insertion order (final tie-breaker)
    # For the start cell, g = 0 so f = h
    open_heap = [(heuristic(start, goal), heuristic(start, goal), counter, start)]

    # g_score[cell] = cheapest known cost to reach that cell from start
    g_score = {start: 0}

    # came_from[cell] = the cell we arrived from on the best known path, for rebuilding the path later
    came_from = {}

    # cells that have already been explored
    closed = set()

    # Keep exploring until theres nothing left to explore
    while open_heap:
        # Pull out the cells with lowest f-score
        _, _, _, current = heapq.heappop(open_heap)

        # Skip stale heap entries: a cell can be pushed multiple times if a better route is found later. Ignores ones already finished
        if current in closed:
            continue
        closed.add(current)
        nodes_expanded += 1

        # Goal reached: walk backwards through came_from to rebuild path
        if current == goal:
            path = [current]
            while current in came_from:
                current = came_from[current]
                path.append(current)
            path.reverse()
            record(path)
            return path
        
        # Look at every cell Remy can legally move to from here
        for nxt in valid_moves(current, grid):
            # Each move costs 1, so the neighbor's cost is current's + 1
            tentative_g = g_score[current] + 1

            # Prune: if even the best-case total (cost so far + heuristic estimate to goal)
            # exceeds max_steps, this route is a dead end
            if tentative_g + heuristic(nxt, goal) > max_steps:
                continue

            # Only updates if this is a cheaper route than any seen before
            if tentative_g < g_score.get(nxt, float("inf")):
                g_score[nxt] = tentative_g
                came_from[nxt] = current
                h = heuristic(nxt, goal)
                counter += 1
                # push the neighbor with f = g + h
                heapq.heappush(open_heap, (tentative_g + h, h, counter, nxt))
    # Open set emptied without reaching the goal: no valid path
    record(None)
    return None

# Function to print Remy's traveled path through the grid
def print_path(grid, path):
    # Stores each step Remy takes + replaces the traveled cell with a *
    display = [[str(cell) for cell in row] for row in grid]
    for r, c in path[1:-1]:
        display[r][c] = '*'
    for row in display:
        print(*row)

if __name__ == "__main__":
    # Allows user to select number of runs
    while True:
        try:
            num = int(input("How many test runs?: "))
            break
        except ValueError: # Refuses any non-integer input
            print("Please enter a whole number.")

    # Runs the algorithm however many times the user requested, once for each grid size
    count = 0
    while count < num:
        count += 1
        
        # Building our grids for Remy
        for make_grid in (create_grid_5x5, create_grid_10x10, create_grid_50x50):
            grid = make_grid()

            # Storing our statistics (runtime, steps taken, cells explored)
            stats = {}
            path = traverse_grid(grid, stats=stats)
            
            # Returns an error if Remy exceeds the max steps
            if path is None:
                print(f"Remy cannot reach the goal within {len(grid) * 2} steps... :()")
            # If Remy is fast enough, the algorithm completes + prints his final path, alongside his stats
            else:
                print()
                print(f"Test run #{count}")
                print("Remy's path (* = steps taken): ")
                print_path(grid, path)
                print(f"Steps: {len(path) - 1}")
                print(f"Cells Explored: {stats['nodes_expanded']}")
                print(f"Runtime: {stats['runtime_sec'] * 1000:.3f} ms")
            print()
 