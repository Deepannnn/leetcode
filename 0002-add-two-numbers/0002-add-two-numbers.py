# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        sum1=0
        dig=1
        while l1 is not None:
            sum1+=l1.val*dig
            dig*=10
            l1=l1.next
        sum2=0
        dig=1
        while l2 is not None:
            sum2+=l2.val*dig
            dig*=10
            l2=l2.next

        add=sum1+sum2
        if add == 0:
            return ListNode(0)
        node=ListNode(0)
        temp=node
        while add > 0:
            rem=add % 10
            temp.next=ListNode(rem)
            temp=temp.next
            add //=10
        return node.next    