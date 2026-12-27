class Solution(object):
    def convert(self, s, numRows):
        if numRows==1 or numRows>=len(s):
            return s
        flag=1
        curr=0
        row=[""]*numRows
        for i in s:
            row[curr]+=i
            if curr==0:
               flag=1
            elif curr==numRows-1:
                flag=-1
            curr+=flag
        return "".join(row)
               
            
            
        