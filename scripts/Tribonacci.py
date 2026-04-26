class Solution:
    def tribonacci(self, n: int) -> int:
        F = [0] * (n+1)
        F[0] = 0
        F[1] = 1
        F[2] = 1
        print("F - ", F)

        for i in range(3, n+1):
            F[i] = F[i-1] + F[i-2] + F[i-3]
        
        print(F)
        return F[n]

if __name__ == "__main__":
    print(Solution().tribonacci(5))