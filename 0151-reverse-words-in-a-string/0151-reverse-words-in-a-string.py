class Solution:
    def reverseWords(self, s: str) -> str:
        lst = s.split()
        lst1 = lst[::-1]
        new_s = " ".join(lst1)
        return new_s
        