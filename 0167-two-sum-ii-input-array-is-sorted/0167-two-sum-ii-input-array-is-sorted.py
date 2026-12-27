class Solution(object):
    def twoSum(self, numbers, target):
        list1={}
        for i,num in enumerate(numbers):
            nums=target-num
            if nums in list1:
                return [list1[nums]+1,i+1]
            list1[num]=i
        return []               

        