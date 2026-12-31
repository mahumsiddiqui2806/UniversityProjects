graph = {
    'S': {'A': 3, 'B': 8},
    'A': {'S': 3, 'C': 9, 'D': 5},
    'B': {'S': 8, 'D': 9},
    'C': {'A': 9, 'D': 9, 'E': 3},
    'D': {'A': 5, 'B': 9, 'C': 9, 'E': 4, 'G': 7},
    'E': {'C': 3, 'D': 4, 'G': 2},
    'G': {'D': 7, 'E': 2}
}

h = {'S': 8, 'A': 6, 'B': 12, 'C': 1, 'D': 6, 'E': 2, 'G': 0}


def greedy(graph, start, goal):
    frontier = [(h[start], start, [start], 0)]   # (h, node, path, cost)
    explored = []

    while frontier:
        lowest = min(frontier)        # lowest h, ties alphabetical
        frontier.remove(lowest)
        _, node, path, cost = lowest

        print("\nExpanding:", node, "h =", h[node])

        if node == goal:
            print("Goal found!")
            print("Path:", path, "Cost:", cost)
            return path

        explored.append(node)

        for child, step in graph[node].items():
            waiting = [item[1] for item in frontier]
            if child not in explored and child not in waiting:
                frontier.append((h[child], child, path + [child], cost + step))

        print("Frontier:", [(n, hv) for hv, n, p, c in sorted(frontier)])
        print("Explored:", explored)

    print("Goal not found.")
    return None


greedy(graph, 'S', 'G')