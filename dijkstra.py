import heapq


def dijkstra(graph, start, goal):
    if start not in graph or goal not in graph:
        return None, None

    if start == goal:
        return [start], 0

    pq = [(0, start, [start])]
    visited = set()

    while pq:
        distance, current, path = heapq.heappop(pq)

        if current in visited:
            continue
        visited.add(current)

        if current == goal:
            return path, distance

        for neighbor, weight in graph[current].items():
            if neighbor not in visited:
                heapq.heappush(pq, (distance + weight, neighbor, path + [neighbor]))

    return None, None


if __name__ == "__main__":
    from graph import graph

    start_node = "Las Navas Public Market"
    goal_node = "Municipal Hall"
    path, total_dist = dijkstra(graph, start_node, goal_node)
    if path:
        print(f"Shortest route from {start_node} to {goal_node}:")
        print(" -> ".join(path))
        print(f"Total distance: {total_dist} meters")
    else:
        print(f"No route found from {start_node} to {goal_node}.")

    print()

    isolated_node = "Brgy. Lumalaog"
    path, total_dist = dijkstra(graph, start_node, isolated_node)
    if path:
        print(f"Shortest route from {start_node} to {isolated_node}:")
        print(" -> ".join(path))
        print(f"Total distance: {total_dist} meters")
    else:
        print(f"No route found from {start_node} to {isolated_node}.")
