graph = {
    'S': ['A', 'B'],
    'A': ['C', 'D', 'S'],
    'B': ['D', 'S'],
    'C': ['A', 'D', 'E'],
    'D': ['A', 'B', 'C', 'E', 'G'],
    'E': ['C', 'D', 'G'],
    'G': ['D', 'E']
}


def dls(graph, start, goals, limit):
    frontier = [(start, [start])]
    explored = []

    while frontier:
        print("\nFrontier:", [n for n, p in frontier])
        print("Explored:", explored)

        node, path = frontier.pop()
        depth = len(path) - 1
        print("Selected node:", node, "at depth", depth)

        if node in goals:
            return path

        explored.append(node)

        if depth < limit:
            for child in reversed(graph[node]):
                if child not in path:     # stops cycles
                    frontier.append((child, path + [child]))

    return None


def iddfs(graph, start, goals):
    # a path without repeats has at most len(graph) - 1 edges
    for limit in range(len(graph)):
        print("\n===== Depth limit:", limit, "=====")
        path = dls(graph, start, goals, limit)

        if path:
            print("\nGoal found!")
            print("Path:", path)
            return path

    print("Goal not found.")
    return None


iddfs(graph, 'S', ['G'])