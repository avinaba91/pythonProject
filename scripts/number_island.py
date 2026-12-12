from collections import deque



def number_of_islands(grid):
    rows, columns = len(grid),len(grid[0])
    islands = 0
    directions =[(1,0),(-1,0), (0,1), (0,-1)]
    visited = set()
    for r in range(rows):
        for c in range(columns):
            if grid[r][c] != "1" or (r,c) in visited:
                continue
            islands += 1
            visited.add((r,c))
            queue = deque([(r,c)])
            while queue:
                curr_r,curr_c = queue.popleft()
                for dr, dc in directions:
                    nr, nc = curr_r + dr, curr_c + dc
                    if (0 <= nr < rows 
                        and 0 <= nc < columns 
                        and grid[nr][nc] == "1" 
                        and (nr,nc) not in visited):
                        visited.add((nr,nc))
                        queue.append((nr,nc))
    return islands

grid = [
    ["1", "1", "0", "0"],
    ["1", "0", "0", "1"],
    ["0", "0", "1", "1"]
]

print(number_of_islands(grid))

