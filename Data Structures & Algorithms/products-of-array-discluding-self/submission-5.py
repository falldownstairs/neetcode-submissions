class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        preProduct = [1] * len(nums)
        postProduct = [1] * len(nums)

        for i in range(1, len(nums)):
            preProduct[i] = nums[i-1] * preProduct[i-1]
            postProduct[len(nums) - 1 - i] = postProduct[len(nums) - i] * nums[len(nums)- i]
        for i in range(len(nums)):
            res[i] = preProduct[i] * postProduct[i]
        return res

    """
    nums = [1,2,3,4]
    preProduct = [1, 1, 2, 6]
    postProduct = [24, 12, 4, 1]
    """