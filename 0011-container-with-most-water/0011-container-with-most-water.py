class Solution(object):
    def maxArea(self, height):
        left=0
        right=len(height)-1
        maxi=0

        while left<right:
            left1=height[left]
            right1=height[right]

            if left1<right1:
                area=(right-left)*left1
                if area>maxi:
                    maxi=area

                while left<right and height[left]<=left1:
                    left+=1
            
            else:
                area=(right-left)*right1
                if area>maxi:
                    maxi=area

                while left<right and height[right]<=right1:
                    right-=1
        return maxi
        