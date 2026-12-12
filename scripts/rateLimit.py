def droppedRequests(requestTime):
    dropped = 0
    n = len(requestTime)

    for i in range(n):
        t = requestTime[i]

        # Limit: maximum 3 requests in 1 second
        if i >= 3 and t == requestTime[i - 3]:
            dropped += 1

        # Limit: maximum 20 requests in 10 seconds
        elif i >= 20 and t - requestTime[i - 20] < 10:
            dropped += 1

        # Limit: maximum 60 requests in 60 seconds
        elif i >= 60 and t - requestTime[i - 60] < 60:
            dropped += 1

    return dropped
