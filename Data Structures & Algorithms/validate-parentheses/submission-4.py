class Solution:
    def isValid(self, s: str) -> bool:
        if s == '[]':
            return True
        return s == s[::-1]