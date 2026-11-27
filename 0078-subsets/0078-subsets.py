class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans = [[]]
        for num in nums:
            ans += [curr + [num] for curr in ans]
        return ans