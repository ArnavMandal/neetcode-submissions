# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        # we can use a key value hashmap 
        # key being the value and the hash being its idx
        # if the next is in the hash we know theres a cycle starting at that idx 
        visited = set()
        cur = head
        while cur:
            if cur in visited:
                return True
            else:
                visited.add(cur)
                cur = cur.next
        return False