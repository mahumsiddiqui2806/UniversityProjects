def create_graph():
    graph, h = {}, {}

    for _ in range(int(input("Enter the number of vertices: "))):
        vertex = input("Enter vertex: ")
        graph[vertex] = []
        h[vertex] = int(input("Enter h of " + vertex + ": "))

    for _ in range(int(input("Enter the number of edges: "))):
        u = input("Enter start vertex of edge: ")
        v = input("Enter end vertex of edge: ")
        if u in graph and v in graph:
            graph[u].append(v)
            graph[v].append(u)  # undirected graph
        else:
            print("Error: One or both vertices not found.")

    return graph, h


def beam_search(graph, h, start, goal, k):
    frontier = [(start, [start])]   # the current level
    explored = []
    seen = [start]

    while frontier:
        print("\nFrontier:", [(n, h[n]) for n, p in frontier])
        candidates = []

        for node, path in frontier:
            print("Expanding:", node)

            if node == goal:
                print("Goal found!")
                print("Path:", path)
                return path

            explored.append(node)

            for child in graph[node]:
                if child not in seen:
                    seen.append(child)
                    candidates.append((child, path + [child]))

        candidates.sort(key=lambda item: (h[item[0]], item[0]))
        frontier = candidates[:k]       # keep only the best k

        print("Discarded:", [n for n, p in candidates[k:]])
        print("Explored:", explored)

    print("Goal not found (it may have been discarded).")
    return None


graph, h = create_graph()
start = input("Enter starting vertex: ")
goal = input("Enter goal vertex: ")
k = int(input("Enter beam width: "))

if start in graph:
    beam_search(graph, h, start, goal, k)
else:
    print("Start vertex not found.")