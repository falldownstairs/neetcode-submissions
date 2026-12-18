class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currSum = nums[0]
        best = currSum
        
        for i in range(1, len(nums)):
            if nums[i] > currSum and currSum < 0:
                currSum = nums[i]
            else:
                currSum += nums[i]
            best = max(best, currSum)
        return best