def create_graph():
    graph, h = {}, {}

    for _ in range(int(input("Enter the number of vertices: "))):
        vertex = input("Enter vertex: ")
        graph[vertex] = {}
        h[vertex] = int(input("Enter h of " + vertex + ": "))

    for _ in range(int(input("Enter the number of edges: "))):
        u = input("Enter start vertex of edge: ")
        v = input("Enter end vertex of edge: ")
        cost = int(input("Enter cost of edge: "))
        if u in graph and v in graph and cost > 0:
            graph[u][v] = cost
            graph[v][u] = cost  # undirected graph
        else:
            print("Error: Unknown vertex or cost not positive.")

    return graph, h


def astar(graph, h, start, goal):
    frontier = [(h[start], start, 0, [start])]   # (f, node, g, path)
    explored = []
    best_g = {start: 0}

    while frontier:
        lowest = min(frontier)          # lowest f, ties alphabetical
        frontier.remove(lowest)
        f, node, g, path = lowest
        print("\nExpanding:", node, "g =", g, "f =", f)

        if node == goal:
            print("Goal found!")
            print("Path:", path, "Cost:", g)
            return path

        explored.append(node)

        for child, cost in graph[node].items():
            new_g = g + cost
            if child not in best_g or new_g < best_g[child]:
                best_g[child] = new_g
                frontier = [x for x in frontier if x[1] != child]
                frontier.append((new_g + h[child], child, new_g, path + [child]))

        print("Frontier:", [(n, fv) for fv, n, _, _ in sorted(frontier)])
        print("Explored:", explored)

    print("Goal not found.")
    return None


graph, h = create_graph()
start = input("Enter starting vertex: ")
goal = input("Enter goal vertex: ")

if start in graph:
    astar(graph, h, start, goal)
else:
    print("Start vertex not found.")