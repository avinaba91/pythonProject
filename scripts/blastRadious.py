from collections import deque



def blast_radius(graph, start):
    result = []
    visited = set()

    queue = deque([start])
    result.append(start)
    visited.add(start)

    while queue:
        curr_node = queue.popleft()
        services = graph[curr_node]
        for service in services:
            if service not in visited:
                result.append(service)
                visited.add(service)
                queue.append(service)

    return result


graph = {
    "payment": ["checkout", "orders"],
    "checkout": ["inventory"],
    "orders": ["shipping"],
    "inventory": ["analytics"],
    "shipping": ["analytics"],
    "analytics": []
}

print(blast_radius(graph, "payment"))