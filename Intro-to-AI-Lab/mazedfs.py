def read_maze():
    rows = int(input("Enter number of rows: "))
    print("Enter each row using 0 = open, 1 = wall (e.g. 0 0 1 0)")
    return [input(f"Row {i}: ").split() for i in range(rows)]


def is_open(maze, cell):
    r, c = cell
    return 0 <= r < len(maze) and 0 <= c < len(maze[r]) and maze[r][c] == "0"


def dfs(maze, start, goal):
    frontier = [(start, [start])]   # stack of (cell, path)
    explored = []

    while frontier:
        cell, path = frontier.pop()     # take the newest

        if cell in explored:
            continue

        explored.append(cell)
        print("Expanding:", cell)

        if cell == goal:
            return path

        r, c = cell
        moves = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]  # up, down, left, right

        for nxt in reversed(moves):
            if is_open(maze, nxt) and nxt not in explored:
                frontier.append((nxt, path + [nxt]))

    return None


maze = read_maze()
start = tuple(map(int, input("Start (row col): ").split()))
goal = tuple(map(int, input("Goal (row col): ").split()))

if not is_open(maze, start) or not is_open(maze, goal):
    print("Start and goal must be open cells inside the maze.")
else:
    path = dfs(maze, start, goal)

    if path:
        print("\nPath:", path)
        print()
        for r, row in enumerate(maze):
            print(" ".join("*" if (r, c) in path else v for c, v in enumerate(row)))
    else:
        print("No path found.")