# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

import math

class Solution:
    def insertGreatestCommonDivisors(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if head.next == None:
            return head

        prev = head
        curr = head.next

        while curr:
            gcd = math.gcd(prev.val, curr.val)
            prev.next = ListNode(gcd, curr)
            prev = curr
            curr = curr.next

        return head
