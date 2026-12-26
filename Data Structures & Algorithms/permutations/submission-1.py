class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        size = len(nums)
        def dfs(arr, selected):
            if len(arr) == size:
                res.append(arr.copy())
            for i in range(size):
                if not selected[i]:
                    selected[i] = True
                    arr.append(nums[i])
                    dfs(arr, selected)
                    arr.pop()
                    selected[i] = False
        dfs([], [False for _ in range(size)])
        return res