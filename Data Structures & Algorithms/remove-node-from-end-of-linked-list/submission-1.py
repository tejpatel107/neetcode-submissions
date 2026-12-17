# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        dummy = ListNode(0,head)
        
        left = dummy
        right = head
        
        # iterate till nth node to reposition right
        count = 0
        while count < n:
            right = right.next
            count += 1

        # iterate till right is None so left reaches where right started
        while right:
            left = left.next
            right = right.next

        left.next = left.next.next

        return dummy.next

