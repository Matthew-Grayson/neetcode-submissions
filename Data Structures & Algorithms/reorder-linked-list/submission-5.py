# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # find middle of list using slow/fast pointers
        # bisect lists
        # reverse second half
        # merge lists

        first = second = head
        # bisect list
        while second and second.next:
            first = first.next
            second = second.next.next

        second = first.next

        # separate lists
        first.next = None
        first = head

        # reverse second half
        prev = None

        while second:
            temp = second.next
            second.next = prev
            prev = second
            second = temp
        
        second = prev

        # merge halves

        while second:
            temp1 = first.next
            temp2 = second.next
            first.next = second
            second.next = temp1

            first = temp1
            second = temp2

