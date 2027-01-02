class Solution:
    def isValid(self, s: str) -> bool:
        return s == s[::-1]