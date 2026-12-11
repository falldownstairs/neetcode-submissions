class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numMap = {}
        for i, num in enumerate(nums):
            if num in numMap.keys():
                return [numMap[num], i]
            numMap[target - num] = i

        # [1, 1, 2] target = 3
        # {2 : 1}