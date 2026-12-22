class Solution(object):
    def merge(self, nums1, m, nums2, n):
        """
        :type nums1: List[int]
        :type m: int
        :type nums2: List[int]
        :type n: int
        :rtype: None Do not return anything, modify nums1 in-place instead.
        """
        num1=[]
        num2=[]
        num1=nums1[:m]
        num2=nums2[:n]
        num1.extend(num2)
        num1.sort()
        nums1[:]=num1    
        return nums1