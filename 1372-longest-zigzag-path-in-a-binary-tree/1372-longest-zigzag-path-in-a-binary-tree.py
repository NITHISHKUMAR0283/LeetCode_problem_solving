# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def longestZigZag(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """

        longest = [0]

        def zigzag(curr,is_right):
            if curr is None:
                return 0
            l = 0
            #you can start both in the here or 
            left = None
            right = None
            left =  1+zigzag(curr.left,False)
            
            right =  1+zigzag(curr.right,True)
            
            longest[0] = max(longest[0],max(left,right))
            if is_right:
                return left
            else:
                return right
        zigzag(root,True)
        zigzag(root,False)
        return longest[0]-1
            
        