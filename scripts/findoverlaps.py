def find_overlaps(incidents):
    incidents = sorted(incidents)
    print(incidents)
    overlaps = []
    for i in range(len(incidents)-1):
        curr = incidents[i]
        next = incidents[i+1]

        if next[0] < curr[1]:
            overlaps.append((i, i+1))
    return overlaps

incidents = [
    [1, 5],
    [3, 7],
    [8, 10],
    [9, 12]
]

print(find_overlaps(incidents))