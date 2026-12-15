# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        carry = 0
        val = 0
        start = ListNode()
        curr = start
        while l1 or l2 or carry:
            if l1:
                val += l1.val
                l1 = l1.next
            if l2:
                val += l2.val
                l2 = l2.next
            if carry:
                val += carry
            carry = val // 10
            curr.next = ListNode(val % 10)
            curr = curr.next
            val = 0
        return start.next
