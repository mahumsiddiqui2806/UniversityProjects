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
    cutoff = False

    while frontier:
        print("\nFrontier:", [n for n, p in frontier])
        print("Explored:", explored)

        node, path = frontier.pop()
        depth = len(path) - 1
        print("Selected node:", node, "at depth", depth)

        if node in goals:
            print("Goal found!")
            print("Path:", path)
            return path

        explored.append(node)

        if depth == limit:
            if graph[node]:
                cutoff = True
            continue

        for child in reversed(graph[node]):
            if child not in path:
                frontier.append((child, path + [child]))

    if cutoff:
        print("Cutoff: goal not found within the depth limit.")
    else:
        print("Failure: goal not found.")
    return None

dls(graph, 'S', ['G'], 3)