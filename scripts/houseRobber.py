from typing import List

class houseRobber:
    @staticmethod
    def solution(nums: List[int]):
        dp=[0] * (len(nums)+2)

        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):
            dp[i] = max((dp[i-2]+ nums[i]), dp[i-1])
        return dp[len(nums)-1]


nums = [1,2,3,1]
print(houseRobber.solution(nums=nums))



      