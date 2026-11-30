import heapq

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('C', 2), ('D', 5)],
    'C': [('D', 1)],
    'D': []
}

heuristic = {
    'A': 7,
    'B': 6,
    'C': 2,
    'D': 0
}

def a_star(start, goal):
    heap = [(heuristic[start], 0, start, [start])]
    visited = set()
    while heap:
        f, g, node, path = heapq.heappop(heap)
        if node == goal:
            return path, g
        if node in visited:
            continue
        visited.add(node)
        for neighbor, cost in graph.get(node, []):
            if neighbor not in visited:
                new_g = g + cost
                new_f = new_g + heuristic[neighbor]
                heapq.heappush(heap, (new_f, new_g, neighbor, path + [neighbor]))
    return None, float('inf')

path, cost = a_star('A', 'D')
if path:
    print("Path found:", " -> ".join(path))
    print("Total cost:", cost)
else:
    print("No path found.")
