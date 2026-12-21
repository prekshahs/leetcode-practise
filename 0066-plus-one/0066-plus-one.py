class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        li=[]
        n=0
        for i in digits:
            n=n*10
            n=n+i
        n=n+1
        while n!=0:
            r=n%10
            li.append(r)
            n=n//10
        li.reverse()
        return li