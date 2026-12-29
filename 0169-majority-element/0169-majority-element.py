class Solution(object):
    def majorityElement(self, nums):
        num=None
        count=0

        for i in nums:
            if count==0:
                num=i
            if num==i:
                count+=1
            else:
                count-=1
        return num
         
        

        
                
        