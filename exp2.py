import heapq

# Graph represented as an adjacency list
graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 6)],
    'C': [('F', 5)],
    'D': [('G', 2)],
    'E': [('G', 1)],
    'F': [('G', 2)],
    'G': []
}

# Heuristic values (estimated cost to goal)
heuristic = {
    'A': 7,
    'B': 6,
    'C': 4,
    'D': 2,
    'E': 1,
    'F': 2,
    'G': 0
}

def a_star(start, goal):
    # Priority queue: (f(n), node)
    open_list = []
    heapq.heappush(open_list, (heuristic[start], start))

    # Cost from start to each node
    g_cost = {node: float('inf') for node in graph}
    g_cost[start] = 0

    # Parent dictionary to reconstruct path
    parent = {start: None}

    while open_list:
        f, current = heapq.heappop(open_list)

        if current == goal:
            # Reconstruct path
            path = []
            while current is not None:
                path.append(current)
                current = parent[current]
            path.reverse()
            return path, g_cost[goal]

        for neighbor, cost in graph[current]:
            new_g = g_cost[current] + cost

            if new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                f_cost = new_g + heuristic[neighbor]
                heapq.heappush(open_list, (f_cost, neighbor))
                parent[neighbor] = current

    return None, float('inf')

# ---------------- MAIN PROGRAM ----------------

start = input("Enter Start Node: ").strip().upper()
goal = input("Enter Goal Node: ").strip().upper()

if start not in graph or goal not in graph:
    print("Invalid start or goal node!")
else:
    path, cost = a_star(start, goal)

    if path:
        print("\nShortest Path:", " -> ".join(path))
        print("Total Cost:", cost)
    else:
        print("No path found.")