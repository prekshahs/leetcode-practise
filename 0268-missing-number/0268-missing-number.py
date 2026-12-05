class Solution(object):
    def missingNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        low, high = 0, len(nums)
        while low < high:
            mid = (low + high) // 2
            if nums[mid] > mid:
                high = mid
            else:
                low = mid + 1
        return low