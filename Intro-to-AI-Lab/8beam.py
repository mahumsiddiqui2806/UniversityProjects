def read_board(name):
    print("Enter", name, "state row by row, 0 for blank (e.g. 1 2 3)")
    board = []
    for i in range(3):
        board += map(int, input(f"Row {i + 1}: ").split())
    return tuple(board)


def heuristic(state, goal):
    total = 0
    for i, tile in enumerate(state):
        if tile != 0:
            j = goal.index(tile)
            total += abs(i // 3 - j // 3) + abs(i % 3 - j % 3)
    return total


def neighbours(state):
    blank = state.index(0)
    row, col = divmod(blank, 3)

    for dr, dc, move in [(-1, 0, "Up"), (1, 0, "Down"),
                         (0, -1, "Left"), (0, 1, "Right")]:
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            board = list(state)
            new = r * 3 + c
            board[blank], board[new] = board[new], board[blank]
            yield tuple(board), move


def solvable(start, goal):
    def parity(state):
        t = [x for x in state if x != 0]
        return sum(a > b for i, a in enumerate(t) for b in t[i + 1:]) % 2
    return parity(start) == parity(goal)


def show(state):
    for i in range(0, 9, 3):
        print(*state[i:i + 3])
    print()


def beam_search(start, goal, k):
    frontier = [(start, [start], [])]   # (state, path, moves)
    seen = {start}
    level = 0

    while frontier:
        print("Level", level, "h values:",
              [heuristic(s, goal) for s, p, m in frontier])
        candidates = []

        for state, path, moves in frontier:
            if state == goal:
                return path, moves

            for child, move in neighbours(state):
                if child not in seen:
                    seen.add(child)
                    candidates.append((child, path + [child], moves + [move]))

        candidates.sort(key=lambda x: heuristic(x[0], goal))
        frontier = candidates[:k]
        level += 1

    return None


start = read_board("start")
goal = read_board("goal")

if sorted(start) != list(range(9)) or sorted(goal) != list(range(9)):
    print("Use each number from 0 to 8 exactly once.")
elif not solvable(start, goal):
    print("This puzzle has no solution.")
else:
    k = int(input("Enter beam width: "))
    result = beam_search(start, goal, k)

    if result:
        path, moves = result
        print("\nSolved in", len(moves), "moves:", moves, "\n")
        for state in path:
            show(state)
    else:
        print("Goal not found. Try a bigger beam width.")