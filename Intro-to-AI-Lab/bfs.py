graph = {
    "A": ["B", "C"],
    "B": ["A", "G", "H"],
    "C": ["A", "F"],
    "D": ["E",],
    "E": ["B"],
    "F": ["C"],
}


def bfs(graph, start):
    frontier = [start]   # waiting in line
    explored = []        # already expanded

    while frontier:
        node = frontier.pop(0)
        explored.append(node)

        for neighbour in graph[node]:
            if neighbour not in explored and neighbour not in frontier:
                frontier.append(neighbour)

        print("Expanding:", node)
        print("  Frontier:", frontier)
        print("  Explored:", explored)

    return explored


print("BFS order:", bfs(graph, "A"))