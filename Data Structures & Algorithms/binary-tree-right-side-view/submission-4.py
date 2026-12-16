# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque()
        q.append(root)
        res = []
        while q:
            rightMost = None
            for i in range(len(q)):
                curr = q.popleft()
                if curr:
                    rightMost = curr.val
                    q.append(curr.left)
                    q.append(curr.right)
            if rightMost != None:
                res.append(rightMost)
        return res
