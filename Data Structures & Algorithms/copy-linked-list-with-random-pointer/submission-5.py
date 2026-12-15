"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        nodeMap = {None: None}
        start = Node(0)
        curr = start
        headStart = head
        while head:
            curr.next = Node(head.val)
            curr = curr.next
            nodeMap[head] = curr
            head = head.next
        curr = start.next
        head = headStart
        while curr:
            curr.random = nodeMap[head.random]
            curr = curr.next
            head = head.next
        return start.next
            
        