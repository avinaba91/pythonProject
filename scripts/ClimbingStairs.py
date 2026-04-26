from typing import List


class ClimbingStairs:

    @staticmethod
    def solution(cost: List[int]):
        dp = [0] * (len(cost)+1)
        dp[0] = cost[0]

        for i in range(1, len(cost)):
            if i == 1:
                dp[i] = min(dp[i-1], dp[i])
            dp[i] = min(dp[i-2] + cost[i-2], dp[i-1]+ cost[i-1])
        
        print(dp)
        return dp[len(cost)-1]

cost = [1,100,1,1,1,100,1,1,100,1]
print(ClimbingStairs.solution(cost))