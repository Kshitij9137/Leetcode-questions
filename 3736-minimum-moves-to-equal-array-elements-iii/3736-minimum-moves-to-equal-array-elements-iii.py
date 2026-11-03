class Solution:
    def minMoves(self, nums: List[int]) -> int:
        n = len(nums)
        m = max(nums)
        return (m*n)-sum(nums) 