class Solution:
    def jump(self, nums: List[int]) -> int:
        i = 0
        jumps = 0
        while i < len(nums) - 1:
            next_pos = i
            for j in range(i+1, i+nums[i] + 1):
                if j >= len(nums) - 1 or j + nums[j] > next_pos + nums[next_pos]:
                    next_pos = j
            i = next_pos
            jumps += 1
        return jumps