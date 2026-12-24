class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        acc = []
        for num in nums: 
            acc.append(num)
            if num in acc:
                return True
        return False