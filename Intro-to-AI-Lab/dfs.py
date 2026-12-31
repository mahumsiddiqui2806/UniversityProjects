def create_adjacency_list():
    graph = {}

    num_vertices = int(input("Enter the number of vertices: "))
    for _ in range(num_vertices):
        vertex = input("Enter vertex: ")
        graph[vertex] = []

    num_edges = int(input("Enter the number of edges: "))
    for _ in range(num_edges):
        u = input("Enter start vertex of edge: ")
        v = input("Enter end vertex of edge: ")
        if u in graph and v in graph:
            graph[u].append(v)
            graph[v].append(u)  # undirected graph
        else:
            print("Error: One or both vertices not found.")

    return graph


def dfs(graph, start):
    frontier = [start]   
    explored = []        

    while frontier:
        node = frontier.pop()   # take the newest one

        explored.append(node)

        for neighbour in reversed(graph[node]):
            if neighbour not in explored:
                if neighbour in frontier:
                    frontier.remove(neighbour)   # move it to the top
                frontier.append(neighbour)

        print("Expanding:", node)
        print("  Frontier:", frontier)
        print("  Explored:", explored)

    return explored


graph = create_adjacency_list()
start = input("Enter starting vertex: ")

if start in graph:
    print("DFS order:", dfs(graph, start))
else:
    print("Start vertex not found.")