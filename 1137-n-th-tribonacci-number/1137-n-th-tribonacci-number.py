class Solution:
    def tribonacci(self, n: int) -> int:
        def DP(n):
            if n == 0: return 0
            if n == 1: return 1
            if n == 2: return 1
            if arr[n] != -1:
                return arr[n]
            arr[n] = DP(n-3) + DP(n-2) + DP(n-1)
            return arr[n]
        arr = [-1] * (n+1)
        return DP(n)