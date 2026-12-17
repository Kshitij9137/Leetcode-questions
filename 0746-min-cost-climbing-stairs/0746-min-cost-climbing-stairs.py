class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        prev1 = cost[0]
        prev2 = cost[1]
        for i in range(2,len(cost)):
            curr = min(prev1,prev2) + cost[i]
            prev1 = prev2
            prev2 = curr
        return min(prev1,prev2)