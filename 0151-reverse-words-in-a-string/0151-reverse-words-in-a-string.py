class Solution:
    def reverseWords(self, s: str) -> str:
        lst = s.split()
        lst1 = lst[::-1]
        return " ".join(lst1)
        