# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        if p.val > q.val:
            high, low = p.val, q.val
        else:
            high, low = q.val, p.val
        def dfs(root):
            if root.val == high or root.val == low:
                return root
            elif root.left and root.right:
                if low <= root.val and high >= root.val:
                    return root
                elif low <= root.val and high < root.val:
                    return dfs(root.left)
                else:
                    return dfs(root.right)
            elif root.right:
                return dfs(root.right)
            else:
                return dfs(root.left)
        return dfs(root)