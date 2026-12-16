# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.best = 0
        def dfs(root):
            if not root:
                return 0
            leftSum = dfs(root.left)
            rightSum = dfs(root.right) 
            d = leftSum + rightSum
            self.best = max(self.best, d)
            return max(leftSum, rightSum) + 1
        dfs(root)
        return self.best