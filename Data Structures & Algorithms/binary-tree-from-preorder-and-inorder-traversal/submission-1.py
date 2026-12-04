# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_map = {value: index for index, value in enumerate(inorder)}
        indx=0
        x=len(preorder)
         
        def f(left,right):
            nonlocal indx
            if left>=right:
                return None
            mid=inorder_map[preorder[indx]]
            root=TreeNode(preorder[indx])
            indx+=1
            
            root.left= f(left,mid)
            root.right=f(mid+1,right)

            return root

        root=f(0,len(preorder))
        return root
        