# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # ok so for this one, we have a list of linked lists and we 
        # can do a merge sort so we keep on merging 2 lists at a time
        # and at each lvl we merge the merged list
        # we already know the work for merging 2 lists 
        # so we just need to do that over and over like merge sort
        if not lists or len(lists) == 0:
            return None
        while len(lists) > 1:
            mergedLists = []
            for i in range(0, len(lists), 2): # we do every 2 merge
                list1 = lists[i]
                if i+1 < len(lists):
                    list2 = lists[i + 1]
                else:
                    list2 = None
                mergedLists.append(self.mergeList(list1, list2))
            lists = mergedLists
        return lists[0]
        
    def mergeList(self, l1, l2):
        dummy = ListNode()
        tail = dummy
        list1 = l1
        list2 = l2
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        if list1:
            tail.next = list1
        elif list2:
            tail.next = list2
        return dummy.next