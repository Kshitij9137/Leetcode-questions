class Solution:
    def rob(self, nums: list[int]) -> int:
        if not nums:
            return 0
        if len(nums) == 1:
            return nums[0]
            
        # Track max money robbed up to two houses ago and one house ago
        prev2 = 0  # represents dp[i-2]
        prev1 = 0  # represents dp[i-1]
        
        for num in nums:
            # Current max is either:
            # 1. Robbing the current house + max from 2 houses ago (prev2)
            # 2. Skipping the current house, keeping max from 1 house ago (prev1)
            current = max(prev1, prev2 + num)
            prev2 = prev1
            prev1 = current
            
        return prev1