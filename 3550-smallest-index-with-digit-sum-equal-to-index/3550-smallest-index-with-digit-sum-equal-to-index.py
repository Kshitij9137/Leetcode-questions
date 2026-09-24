class Solution:

    def sod(self,n):
        ans = 0
        while n > 0:
            ans += n % 10
            n //= 10
        return ans

    def smallestIndex(self, nums: List[int]) -> int:

        for i in range(len(nums)):
            if i == self.sod(nums[i]):
                return i
        return -1
