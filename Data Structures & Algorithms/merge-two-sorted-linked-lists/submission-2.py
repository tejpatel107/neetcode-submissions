# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        
        if list1 and not list2:
            return list1
        elif list2 and not list1:
            return list2

        start, curr = None, None

        while list1 and list2:

            if list1.val < list2.val:
                if curr:
                    curr.next = list1
                    curr = curr.next
                else:
                    curr = list1
                    start = list1
                list1 = list1.next
                curr.next = None
            else:
                if curr is not None:
                    curr.next = list2
                    curr = curr.next
                else:
                    curr = list2
                    start = list2
                list2 = list2.next

        if list1:
            curr.next = list1

        if list2:
            curr.next = list2

        return start

                