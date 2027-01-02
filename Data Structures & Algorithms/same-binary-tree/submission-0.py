# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # we want to check if every node is the same, I check the false conditions 
        # so if null p and q or null q and p and then if the vals are non null but not equal its false, then these r the conditions that immediate fail
        if not p and not q:
            return True
        
        if q and not p:
            return False
        
        if p and not q:
            return False
        
        if p.val != q.val:
            return False
        
        l = self.isSameTree(p.left, q.left)
        r = self.isSameTree(p.right, q.right)

        return l and r