class Solution(object):
    def arrangeCoins(self, n):
        """
        :type n: int
        :rtype: int
        """
        i=1
        j=n
        count=0

        while i<=j:
            j=j-i
            count=i
            i=i+1
        return count        