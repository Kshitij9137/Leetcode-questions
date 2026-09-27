class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False 
        char_list = list(s)
        for i in t:
            if i in char_list:
                char_list.remove(i)
            else:
                return False
        return len(char_list) == 0