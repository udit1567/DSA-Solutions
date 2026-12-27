class Solution:
    def largestElement(self, nums):
        largest = nums[0]
        for x in range(1,len(nums)):
            if nums[x] > largest:
                largest = nums[x]
        
        return largest