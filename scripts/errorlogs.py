def topNthError(logs, N):
    counter = {}
    for log in logs:
        service, status = log.split()
        if status == 'ERROR':
            counter[service] = counter.get(service, 0) + 1
    topN = dict(sorted(counter.items(), key= lambda item: item[1], reverse=True))
    return topN

logs = [
    "payment ERROR",
    "checkout ERROR",
    "payment ERROR",
    "inventory ERROR",
    "payment ERROR",
    "checkout ERROR",
    "inventory ERROR",
    "payment ERROR"
]

print(topNthError(logs, 3))
