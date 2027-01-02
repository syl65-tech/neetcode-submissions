class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for num in nums:
            if num == target:
                return nums.find(num)
            return -1