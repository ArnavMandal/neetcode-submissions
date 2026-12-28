# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # ok so lets use fast and slow ptrs, l and r will be intiatlly n + 1 nodes apart so when r gets past end l will be right before the removed node, we can jsut update l.next and then return. we use dummy node to acheive n + 1 node and to track the head of node
        dummy = ListNode(0, head) # val is 0, next is head
        slow = dummy
        fast = head

        for i in range(n):
            fast = fast.next
        
        while fast:
            slow = slow.next
            fast = fast.next
        # now at the node before removed one
        slow.next = slow.next.next
        return dummy.next
            