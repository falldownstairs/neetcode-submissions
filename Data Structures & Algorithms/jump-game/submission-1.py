class Solution:
    def canJump(self, nums: List[int]) -> bool:
        i = 0
        while i < len(nums) - 1:
            if nums[i] == 0:
                return False
            elif i + nums[i] >= len(nums):
                return True
            n = i + 1
            for j in range(n, i + nums[i]+1):
                if j + nums[j] > n + nums[n]:
                    n = j
            i = n
        return True