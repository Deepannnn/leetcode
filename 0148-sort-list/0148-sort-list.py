# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def sortList(self, head):
        list1=[]
        temp=head
        while temp is not None:
            list1.append(temp.val)
            temp=temp.next

        list1.sort()

        temp2=head
        for i in list1:
            temp2.val=i
            temp2=temp2.next
        return head
        