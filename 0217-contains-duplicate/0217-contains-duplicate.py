class Solution(object):
    def containsDuplicate(self, nums):
        list1=set()
        for i in range(len(nums)):
            if nums[i] in list1:
                return True
            list1.add(nums[i])
        return False
        