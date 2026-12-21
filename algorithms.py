import heapq


def dijkstra(graph, start, goal):
    """Member 2: Dijkstra's shortest-path algorithm."""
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


def astar(graph, start, goal, heuristic=None):
    """Member 3: A* shortest-path algorithm."""
    if start not in graph or goal not in graph:
        return None, None

    if start == goal:
        return [start], 0

    if heuristic is None:
        def heuristic(_node, _goal):
            return 0

    frontier = [(heuristic(start, goal), 0, start, [start])]
    best_cost = {start: 0}

    while frontier:
        _, g_cost, current, path = heapq.heappop(frontier)

        if current == goal:
            return path, g_cost

        if g_cost > best_cost.get(current, float("inf")):
            continue

        for neighbor, weight in graph.get(current, {}).items():
            new_g_cost = g_cost + weight
            if new_g_cost < best_cost.get(neighbor, float("inf")):
                best_cost[neighbor] = new_g_cost
                f_score = new_g_cost + heuristic(neighbor, goal)
                heapq.heappush(frontier, (f_score, new_g_cost, neighbor, path + [neighbor]))

    return None, None