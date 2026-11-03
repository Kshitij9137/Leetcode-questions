class Solution:
    def minMoves(self, nums: List[int]) -> int:
        n = len(nums)
        m = max(nums)
        total = sum(nums) 
        return (m*n)-total 