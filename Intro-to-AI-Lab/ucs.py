def create_graph():
    graph = {}

    for _ in range(int(input("Enter the number of vertices: "))):
        graph[input("Enter vertex: ")] = {}

    for _ in range(int(input("Enter the number of edges: "))):
        u = input("Enter start vertex of edge: ")
        v = input("Enter end vertex of edge: ")
        cost = int(input("Enter cost of edge: "))
        if u in graph and v in graph and cost > 0:
            graph[u][v] = cost
            graph[v][u] = cost  # undirected graph
        else:
            print("Error: Unknown vertex or cost not positive.")

    return graph


def ucs(graph, start, goal):
    frontier = [(0, start, [start])]   # (g, node, path)
    explored = []

    while frontier:
        print("\nFrontier:", [(n, g) for g, n, p in frontier])
        print("Explored:", explored)

        lowest = min(frontier)         # lowest g first
        frontier.remove(lowest)
        g, node, path = lowest

        print("Selected node:", node, "with g =", g)

        if node == goal:               # goal test when popped
            print("Goal found!")
            print("Path:", path, "Cost:", g)
            return path

        explored.append(node)

        for child, step_cost in graph[node].items():
            new_g = g + step_cost
            waiting = [item for item in frontier if item[1] == child]

            if child not in explored and not waiting:
                frontier.append((new_g, child, path + [child]))
            elif waiting and new_g < waiting[0][0]:   # cheaper route
                frontier.remove(waiting[0])
                frontier.append((new_g, child, path + [child]))

    print("Goal not found.")
    return None


graph = create_graph()
start = input("Enter starting vertex: ")
goal = input("Enter goal vertex: ")

if start in graph:
    ucs(graph, start, goal)
else:
    print("Start vertex not found.")