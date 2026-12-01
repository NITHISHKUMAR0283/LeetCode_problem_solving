# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):

    def reverseKGroup(self, head, k):
        if k<=1 or not head:
            return head
        
        curr = head

        for i in range(k):
            curr = curr.next
            if curr ==None and i!=k-1:
                return head
        gn = curr

        prev = None
        curr = head
        next = None
        start = head

        for i in range(k):
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        start.next = self.reverseKGroup(curr,k)
        return prev