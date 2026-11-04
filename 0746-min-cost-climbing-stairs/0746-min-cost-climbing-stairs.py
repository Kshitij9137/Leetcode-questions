class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        n = len(cost)
        a = cost[0]
        b = cost[1]
        for i in range(2,n):
            curr = min(a,b) + cost[i]
            a = b
            b = curr
        return min(a,b)