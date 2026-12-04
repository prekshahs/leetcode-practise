class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        mid=0
        high=x
        low=0
        ans=0
        while low<=high:
            mid=(low+high)//2
            if mid*mid<=x:
                ans=mid
                low=mid+1
            else:
                high=mid-1
        return ans            
              