"""BFS and DFS, written by hand. No pathfinding library."""


def bfs(graph, start, goal):
    """BFS: take the OLDEST path first (queue). Fewest connections."""
    queue = [[start]]
    visited = [start]

    while len(queue) > 0:
        path = queue.pop(0)
        current = path[len(path) - 1]

        if current == goal:
            return path

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.append(neighbor)
                queue.append(path + [neighbor])
    return None


def dfs(graph, start, goal):
    """DFS: take the NEWEST path first (stack). Goes deep, then backtracks."""
    stack = [[start]]
    visited = []

    while len(stack) > 0:
        path = stack.pop()
        current = path[len(path) - 1]

        if current == goal:
            return path

        if current not in visited:
            visited.append(current)
            neighbors = graph[current]
            # Add from last to first, so the first neighbor is tried first.
            for i in range(len(neighbors) - 1, -1, -1):
                if neighbors[i] not in visited:
                    stack.append(path + [neighbors[i]])
    return None
