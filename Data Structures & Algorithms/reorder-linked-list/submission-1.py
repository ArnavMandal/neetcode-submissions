# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        # first we do fast and slow ptr to find middle
        # then we take right half, reverse, and merge as we reverse
        # until we meet the middle 
        
        fast, slow = head.next, head
        # find middle
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        # slow should be the middle
        right = slow.next
        # this is the new end
        slow.next = None
        prev = None
        while right:
            tmp = right.next
            right.next = prev
            prev = right
            right = tmp
        # list is reversed
        # now we do alternating addition?
        first, second = head, prev
        # we know usually second half smaller so we can go until that null
        while second:
            temp = first.next
            tmp = second.next
            first.next = second
            first = temp
            second.next = temp
            second = tmp




