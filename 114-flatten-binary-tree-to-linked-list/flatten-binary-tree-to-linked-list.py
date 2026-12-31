# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """

        values = []

        def dfs(node):
            if not node:
                return

            values.append(node)
            dfs(node.left)
            dfs(node.right)

            return

        curr = root

        dfs(curr)

        for i in range(len(values) - 1):
            values[i].left = None
            values[i].right = values[i + 1]

        if values:
            values[-1].left = None
            values[-1].right = None


        

        
        