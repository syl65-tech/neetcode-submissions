class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for num in nums:
            d[num] = target - num 
        for num in nums:
            if num in list(d.values):
                if target-num < num:
                    return [nums.index(target-num), nums.index(num)]
                return [nums.index(num), nums.index(target-num)]

                    