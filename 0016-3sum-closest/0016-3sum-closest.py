class Solution(object):
    def threeSumClosest(self, nums, target):
        nums.sort()
        close=nums[0]+nums[1]+nums[2]
        
        for i in range(len(nums)-2):
            if i>0 and nums[i]==nums[i-1]:
                continue
            left=i+1
            right=len(nums)-1
            while left<right:
                sum=nums[i]+nums[left]+nums[right]
                if sum==target:
                    return sum
                elif abs(sum-target)<abs(close-target):
                    close=sum
                
                if sum>target:
                    right-=1
                else:
                    left+=1
                
        return close

        