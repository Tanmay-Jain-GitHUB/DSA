# Idea - Either rob 1st house or last because they're circular.
# max (rob(0 to n-2), rob(1,n-1))

# Same logic as House Robber so only writing Space Optimised solution
class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        if n<=2:
            return max(nums)

        # 0 to n-2
        prev, curr = nums[0], max(nums[0], nums[1])
        for i in range(2, n-1):
            prev, curr = curr, max(curr, prev+nums[i])
        maxRob1 = curr

        # 1 to n-1
        prev, curr = 0, nums[1]
        for i in range(2,n):
            prev, curr = curr, max(curr, prev+nums[i])

        return max(curr, maxRob1)