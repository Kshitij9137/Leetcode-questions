class Solution:
    def firstUniqChar(self, s: str) -> int:
        ans = 0
        for i in s:
            if s.count(i) == 1:
                return ans
            ans += 1
        return -1