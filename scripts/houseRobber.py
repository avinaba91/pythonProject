#House Robber - Leetcode 198 - Dynamic Programming (Python)


def rob(nums):
    dp = [0] * (len(nums) + 2)
    dp[0] = nums[0]
    dp[1] = max(nums[0], nums[1])

    for i in range(2, len(nums)):
        dp[i] = max(dp[i-1], dp[i-2]+nums[i])

    print(dp)
    return dp[len(nums)-1]


print(rob([2,7,9,3,1]))  # Output: 12