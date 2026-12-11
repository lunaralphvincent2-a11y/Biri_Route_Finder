# algorithms.py
from collections import deque


def bfs_shortest_path(graph, start, goal):
    """
    Breadth-First Search (BFS):
    Explores level by level using a FIFO queue and guarantees the path
    with the fewest edges (segments) in an unweighted graph.
    """
    if start == goal:
        return [start]

    visited = {start}
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        current_node = path[-1]

        for neighbor in graph.get(current_node, []):
            if neighbor not in visited:
                new_path = list(path)
                new_path.append(neighbor)

                if neighbor == goal:
                    return new_path

                visited.add(neighbor)
                queue.append(new_path)

    return None


def dfs_path(graph, start, goal):
    """
    Depth-First Search (DFS):
    Explores as deep as possible along each branch using a LIFO stack.
    Finds a valid path if one exists, though not necessarily the shortest.
    """
    if start == goal:
        return [start]

    visited = set()
    stack = [[start]]

    while stack:
        path = stack.pop()
        current_node = path[-1]

        if current_node not in visited:
            visited.add(current_node)

            # Reversed so neighbors are explored in the listed order
            for neighbor in reversed(graph.get(current_node, [])):
                if neighbor not in visited:
                    new_path = list(path)
                    new_path.append(neighbor)

                    if neighbor == goal:
                        return new_path

                    stack.append(new_path)

    return None
