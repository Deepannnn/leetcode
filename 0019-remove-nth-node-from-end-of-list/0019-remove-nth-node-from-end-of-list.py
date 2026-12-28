# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNthFromEnd(self, head, n):
        temp=head
        j=0
        while temp is not None:
            j+=1
            temp=temp.next
        
        node=ListNode(0,head)
        prev=node
        for i in range(j-n):
            prev=prev.next
        
        prev.next=prev.next.next

        return node.next
        
        return head


        