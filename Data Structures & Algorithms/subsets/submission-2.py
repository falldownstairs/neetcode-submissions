class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = [[]]
        def search(i, curr):
            if i == len(nums):
                return
            for j in range(i, len(nums)):
                curr.append(nums[j])
                res.append(curr.copy())
                search(j + 1, curr)
                curr.pop()
        search(0, [])
        return res