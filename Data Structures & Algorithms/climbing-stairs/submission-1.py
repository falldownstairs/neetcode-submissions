class Solution:
    def climbStairs(self, n: int) -> int:
        prev1 = 1
        prev2 = 0
        for i in range(n):
            temp = prev1 + prev2
            prev2 = prev1
            prev1 = temp
        return prev1