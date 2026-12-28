# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def mergeKLists(self, lists):
        list1=[]
        for head in lists:
            while head is not None:
                list1.append(head.val)
                head=head.next
        list1.sort()

        head=ListNode(0)
        temp=head
        for value in list1:
            temp.next=ListNode(value)
            temp=temp.next
        return head.next