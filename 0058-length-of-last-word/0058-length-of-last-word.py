class Solution(object):
    def lengthOfLastWord(self, s):
        list1=s.split()
        n=len(list1)
        length=len(list1[n-1])
        return length        