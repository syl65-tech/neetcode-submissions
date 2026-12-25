class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ls = []
        for char in s: 
            ls.append(char)
        lt = []
        for char in t:
            lt.append(char)
        ls.sort()
        lt.sort()
        if ls == lt:
            return True 
        return False 
