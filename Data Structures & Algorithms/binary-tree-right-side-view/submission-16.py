# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        q = deque([root])
        final = []

        if not root:
            return []

        while q:
            this_level = []
            for _ in range(len(q)):
                removed = q.popleft()
                this_level.append(removed.val)

                if removed.left:
                    q.append(removed.left)
                
                if removed.right:
                    q.append(removed.right)
            
            final.append(this_level[-1])
        
        return final


        