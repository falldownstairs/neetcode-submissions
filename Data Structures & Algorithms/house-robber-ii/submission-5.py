class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 3:
            return max(nums)
        nums1 = nums.copy()
        nums[1] = max(nums[0], nums[1])
        nums1[2] = max(nums1[1], nums1[2])
        for i in range(2, len(nums) - 1):
            nums[i] = max(nums[i - 1], nums[i - 2] + nums[i])
        for i in range(3, len(nums)):
            nums1[i] = max(nums1[i - 1], nums1[i - 2] + nums1[i])
        print(nums1, nums)
        
        return max(nums1[-1], nums[-2])
        

