from functools import lru_cache
class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        @lru_cache(maxsize=None)
        def is_palindrome(i,j):
            if i >= j:
                return True
            if s[i] != s[j]:
                return False
            return is_palindrome(i+1,j-1)
        count = 0
        for i in range(n):
            for j in range(i,n):
                if is_palindrome(i,j):
                    count += 1
        return count