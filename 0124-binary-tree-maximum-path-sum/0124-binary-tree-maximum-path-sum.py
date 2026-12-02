# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        ans=float('-inf')
        def solve(root):
            nonlocal ans
            if not root:
                return 0
            left=max(0,solve(root.left))
            right=max(0,solve(root.right))
            ans=max(ans,root.val+left+right)
            return root.val+max(left,right)
        solve(root)
        return ans
        