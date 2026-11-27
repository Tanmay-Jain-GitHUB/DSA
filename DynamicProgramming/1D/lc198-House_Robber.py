# Memoization
class Solution:
    def function(self, nums:list[int], index:int, dp:list[int]) -> int:
        if index<0:
            return 0

        if dp[index]!=-1:
            return dp[index]
            
        rob = nums[index] + self.function(nums, index-2, dp)
        notRob = self.function(nums, index-1, dp)
        dp[index] = max(rob, notRob)
        return dp[index]
 
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n<=2:
            return max(nums)
        
        dp = [-1]*n
        return self.function(nums, n-1, dp)

# Tabulation
class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n<2:
            return nums[0]

        dp = [0]*(n)
        dp[0], dp[1] = nums[0], max(nums[0], nums[1])
        for i in range(2, n):
            dp[i] = max(dp[i-1], dp[i-2]+nums[i])

        return max(dp[n-1], dp[n-2])

# Space Optimisation
class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n<=2:
            return max(nums)

        prev, curr = nums[0], max(nums[0], nums[1])
        for i in range(2, n):
            prev, curr = curr, max(curr, nums[i]+prev)

        return curr
        
