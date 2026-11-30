# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        from collections import deque 
        lis=[]
        queue=deque()
        if root:
            queue.append(root)
        while queue:
            lvl=[]
            for _ in range(len(queue)):
                curr=queue.popleft()
                lvl.append(curr.val)

                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)

            lis.append(lvl[-1])

        return lis
        
        