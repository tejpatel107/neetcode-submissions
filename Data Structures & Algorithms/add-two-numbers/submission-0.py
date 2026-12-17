# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        
        curr1, curr2 = l1, l2
        dummy = ListNode()
        dummy.next = ListNode((l1.val + l2.val)%10)
        carry = (l1.val + l2.val) // 10
        curr = dummy.next
        curr1,curr2 = l1.next, l2.next 
        
        while curr1 and curr2:
            if carry > 0:
                curr.next = ListNode((1 + curr1.val + curr2.val)%10)
                carry = (1 + curr1.val + curr2.val) // 10
            else:
                curr.next = ListNode((curr1.val + curr2.val)%10)
                carry = (curr1.val + curr2.val) // 10
            curr = curr.next 
            curr1 = curr1.next
            curr2 = curr2.next

        while curr1:
            if carry > 0:
                curr.next = ListNode((1+curr1.val)%10)
                carry = (1 + curr1.val) // 10
            else:
                curr.next = ListNode(curr1.val%10)
                carry = curr1.val // 10
            curr = curr.next
            curr1 = curr1.next

        while curr2:
            if carry > 0:
                curr.next = ListNode((1+curr2.val)%10)
                carry = (1 + curr2.val) // 10
            else:
                curr.next = ListNode(curr2.val%10)
                carry = curr2.val // 10
            curr = curr.next
            curr2 = curr2.next

        if carry > 0:
            curr.next = ListNode(1)

        return dummy.next