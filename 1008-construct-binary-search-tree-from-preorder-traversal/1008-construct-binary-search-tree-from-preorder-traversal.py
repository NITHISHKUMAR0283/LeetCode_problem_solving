
class Solution(object):
    def construct(self,root,node):
        if root == None:
            return node
        if root.val>node.val:
            root.left = self.construct(root.left,node)
        elif root.val<node.val:
            root.right = self.construct(root.right,node)
        return root
    def bstFromPreorder(self, preorder):
        
        root = TreeNode(preorder[0])

        n = len(preorder)

        for i in range(1,n):
            node = TreeNode(preorder[i])
            self.construct(root,node)
        return root

        