# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        lis=[]
        from collections import deque
        def bfs(root):
            queue=deque()

            if root :
                queue.append(root)
                s=[root.val]
                lis.append(s)

            while queue :
                s=[]
                for _ in range(len(queue)):
                    curr=queue.popleft()
                    if curr.left:
                        queue.append(curr.left)
                        s.append(curr.left.val)
                    if curr.right:
                        queue.append(curr.right)
                        s.append(curr.right.val)
                if s:
                    lis.append(s)

        bfs(root)

        return lis
        