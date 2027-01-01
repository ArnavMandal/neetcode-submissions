# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0
        
        left = self.maxDepth(root.left)
        left += 1
        right = self.maxDepth(root.right)
        right += 1

        if right >= left:
            return right
        else:
            return left
        
        
        # we can use dfs maybe a pre order, and for each child (root.left or right) we process we add 1 to a count, maybe we can do a left depth count and a right and see which one is more depth?