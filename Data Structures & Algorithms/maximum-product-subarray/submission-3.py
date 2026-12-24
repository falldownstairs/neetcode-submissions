class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxProd = max(nums)
        currmax = 1
        currmin = 1
        for num in nums:
            if num == 0:
                currmax, currmin = 1, 1
                continue
            tmp = currmax * num
            currmax = max(currmin * num, currmax * num, num)
            currmin = min(currmin * num, tmp, num)
            maxProd = max(maxProd, currmax)
        return maxProd
            