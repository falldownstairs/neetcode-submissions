# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        c = 0
        curr = head
        while curr:
            c += 1
            curr = curr.next
        start = ListNode()
        start.next = head
        curr = start
        for _ in range(c-n):
            curr = curr.next
        curr.next = curr.next.next
        return start.next
        