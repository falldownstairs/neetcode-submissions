class Solution:
    def trap(self, height: List[int]) -> int:
        res = 0
        pre = [0] * len(height)
        post = [0] * len(height)

        post[0] = height[0]
        for i in range(1, len(height)):
            post[i] = max(post[i-1], height[i])

        pre[len(height) - 1] = height[len(height) - 1]
        for i in range(len(height)-2, -1, -1):
            pre[i] = max(pre[i+1], height[i])
        for i in range(1, len(height)-1):
            res += min(pre[i], post[i]) - height[i]
            
        return res