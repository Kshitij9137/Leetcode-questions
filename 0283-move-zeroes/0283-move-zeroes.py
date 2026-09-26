class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        temp = [0] * len(nums)
        a = 0
        for i in range(len(nums)):
            if nums[i] == 0:
                continue
            temp[a] = nums[i]
            a += 1
        for i in range(len(nums)):
            nums[i] = temp[i]
        