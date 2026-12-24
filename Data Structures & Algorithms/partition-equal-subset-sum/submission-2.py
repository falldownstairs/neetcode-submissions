class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 != 0:
            return False
        target = total // 2
        n = len(nums)

        memo = [[-1] * (target + 1) for _ in range(n)]

        def dfs(i, target):
            if target == 0:
                return True
            elif target < 0 or i == len(nums):
                return False
            elif memo[i][target] != -1:
                return memo[i][target]
            else:
                found = dfs(i + 1, target) or dfs(i + 1, target - nums[i])
                memo[i][target] = found
                return found

        return dfs(0, target)