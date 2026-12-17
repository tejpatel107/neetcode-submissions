# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        
        fast, slow = head.next, head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next
        
        l2 = slow.next
        slow.next = None

        prev = None
        curr = l2
        while l2:
            curr = l2.next
            l2.next = prev
            prev = l2
            l2 = curr
        
        l2 = prev
        l1 = head
        curr = l1
        
        while l1 and l2:
            curr1, curr2 = l1.next, l2.next
            l1.next = l2
            l2.next = curr1
            l1 = curr1
            l2 = curr2

        # return head

        