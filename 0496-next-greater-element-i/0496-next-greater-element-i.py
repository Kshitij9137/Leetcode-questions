class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:

        stack = []
        nge = {}

        # Find next greater element for every number in nums2
        for num in nums2:

            while stack and num > stack[-1]:
                prev = stack.pop()
                nge[prev] = num

            stack.append(num)

        # Remaining elements have no next greater element
        while stack:
            nge[stack.pop()] = -1

        # Build answer for nums1
        ans = []
        for num in nums1:
            ans.append(nge[num])

        return ans