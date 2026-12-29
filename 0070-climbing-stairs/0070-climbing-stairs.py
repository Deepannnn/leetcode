class Solution(object):
    def climbStairs(self, n):
        if n<=3:
            return n
        else:
            b=1
            b1=2
            for i in range(3,n+1):
                sum=b+b1
                b=b1
                b1=sum
        return sum       
        