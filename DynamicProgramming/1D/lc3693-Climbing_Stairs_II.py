# Memoization
class Solution:
    def function(self, n:int, costs:list[int], index:int, dp:list[int]) -> int:
        if index>=n:
            return 0
        
        if dp[index]!=10**9:
            return dp[index]

        # cost to jump to index k is costs[k-1]
        oneStep = 1 + costs[index] + self.function(n, costs, index+1, dp)
        twoStep = 4 + costs[index+1] + self.function(n, costs, index+2, dp) if index<=n-2 else 10**9
        threeStep = 9 + costs[index+2] + self.function(n, costs, index+3, dp) if index<=n-3 else 10**9

        dp[index] = min(oneStep, twoStep, threeStep)
        return dp[index]
        

    def climbStairs(self, n: int, costs: list[int]) -> int:
        dp = [10**9]*n
        return self.function(n, costs, 0, dp)

# Tabulation
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        if n==1:
            return 1+costs[0]
        elif n==2:
            return min(4+costs[1], 2+costs[0]+costs[1])
        elif n==3:
            return min(9+costs[2], 5+costs[2]+min(costs[0],costs[1]), 3+costs[0]+costs[1]+costs[2])
        dp = [10**9]*n

        dp[n-1] = 1+costs[n-1]
        dp[n-2] = min(1+costs[n-2]+dp[n-1], 4+costs[n-1])
        dp[n-3] = min(1+costs[n-3]+dp[n-2], 4+costs[n-2]+dp[n-1], 9+costs[n-1])
        for i in range(n-4, -1, -1):
            dp[i] = min(1+costs[i]+dp[i+1], 4+costs[i+1]+dp[i+2], 9+costs[i+2]+dp[i+3]) 
        return dp[0]

# Space Optimization
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        if n==1:
            return 1+costs[0]
        elif n==2:
            return min(4+costs[1], 2+costs[0]+costs[1])
        elif n==3:
            return min(9+costs[2], 5+costs[2]+min(costs[0],costs[1]), 3+costs[0]+costs[1]+costs[2])

        x = 1+costs[n-1]
        y = min(1+costs[n-2]+x, 4+costs[n-1])
        curr = min(1+costs[n-3]+y, 4+costs[n-2]+x, 9+costs[n-1])
        for i in range(n-4, -1, -1):
            curr, y, x = min(1+costs[i]+curr, 4+costs[i+1]+y, 9+costs[i+2]+x) ,curr ,y 
        return curr

# Leetcode Solution
class Solution:
    def climbStairs(self, n: int, costs: List[int]) -> int:
        f1,f2,f3=0,0,0
        for i in range(n):
            f1, f2, f3 = f2, f3, min(f1+9, f2+4, f3+1) + costs[i]
        return f3
        