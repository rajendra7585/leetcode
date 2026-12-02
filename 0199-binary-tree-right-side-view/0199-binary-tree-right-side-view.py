# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        if not root:
            return []
        q=deque()
        q.append(root)
        ans=[]
        while q:
            n=len(q)
            for i in range(len(q)):
                x=q.popleft()
                if i==n-1:
                    ans.append(x.val)
                if x.left:
                    q.append(x.left)
                if x.right:
                    q.append(x.right)
        return ans
        
        