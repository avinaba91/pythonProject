def dfs(graph, start):
    result = []
    visited = set()
    
    def explore(graph, node):
        if node in visited:
            return
        visited.add(node)
        result.append(node)
        for neighbour in graph[node]:
            explore(graph, neighbour)
    
    explore(graph, start)
    
    return result


graph = {
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": []
}

print(dfs(graph, "A"))