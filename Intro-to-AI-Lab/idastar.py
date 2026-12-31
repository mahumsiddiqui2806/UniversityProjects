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

def idastar(graph, h, start, goal):
    bound = h[start]

    while bound != float("inf"):
        print("\n===== f limit:", bound, "=====")
        frontier = [(start, 0, [start])]   # stack
        next_bound = float("inf")

        while frontier:
            node, g, path = frontier.pop()
            f = g + h[node]

            if f > bound:                  # too costly for this round
                next_bound = min(next_bound, f)
                continue

            print("Expanding:", node, "f =", f)

            if node == goal:
                print("Path:", path, "Cost:", g)
                return path

            for child, cost in reversed(list(graph[node].items())):
                if child not in path:      # stops cycles
                    frontier.append((child, g + cost, path + [child]))

        bound = next_bound

    print("Goal not found.")
    return None


graph, h = create_graph()
start = input("Enter starting vertex: ")
goal = input("Enter goal vertex: ")

if start in graph:
    idastar(graph, h, start, goal)
else:
    print("Start vertex not found.")