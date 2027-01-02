class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for num in nums:
            if num == target:
                ind = nums.index(num)
                return ind 