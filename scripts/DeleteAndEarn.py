def deleteAndEarn(nums: list[int]) -> int:
    if not nums:
        return 0

    max_val = max(nums)
    print(f"max_val - {max_val}")

    # Step 1: Build points array
    # points[v] = total points earned by taking all occurrences of value v
    points = [0] * (max_val + 1)
    for num in nums:
        points[num] += num          # equivalent to num × count(num)

    # Step 2: House Robber DP on points array
    # At each value v, you either:
    #   - Skip it: earn dp[v-1]
    #   - Take it: earn dp[v-2] + points[v]
    if max_val == 0:
        return 0
    if max_val == 1:
        return points[1]

    prev2 = points[0]               # dp[v-2]
    prev1 = max(points[0], points[1])  # dp[v-1]

    for v in range(2, max_val + 1):
        curr = max(prev1, prev2 + points[v])
        prev2 = prev1
        prev1 = curr

    return prev1


# ─── Test cases ───────────────────────────────────────────────
print(deleteAndEarn([3, 4, 2, 3]))   # 6  → take 3,3 (earn 6), must skip 2,4
print(deleteAndEarn([2, 2, 3, 3, 3, 4]))  # 9  → take all 3s (earn 9)
print(deleteAndEarn([1]))            # 1
print(deleteAndEarn([1, 1, 1, 2, 4, 5, 5, 5]))  # 18 → take 1s(3)+5s(15)? 
                                                 # actually take 1s(3)+4(4)+5s(15)
                                                 # but 4 and 5 conflict → take 5s(15)
                                                 # and 1s(3) = 18 ✓