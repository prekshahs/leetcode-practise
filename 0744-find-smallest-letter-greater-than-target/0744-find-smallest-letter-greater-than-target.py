class Solution(object):
    def nextGreatestLetter(self, letters, target):
        """
        :type letters: List[str]
        :type target: str
        :rtype: str
        """
        i=0
        j=len(letters)-1
        larg=0
        while i<=j:
            mid=i+(j-i)//2
            if letters[mid] > target :
                larg=mid
                j=mid-1
            else:
                i=mid+1
        return letters[larg]
        