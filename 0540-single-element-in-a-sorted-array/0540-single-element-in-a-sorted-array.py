class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        s = 0
        e = len(nums) - 1
        while e > s:
            mid = (s + e)//2
            if mid % 2 != 0:
                mid -= 1
            if nums[mid] == nums[mid+1]:
                s = mid + 2
            else:
                e = mid
        return nums[s]
