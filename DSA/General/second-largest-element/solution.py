class Solution:
    def secondLargestElement(self, nums):
        lar= float('-inf')
        slar= float('-inf')

        for i in range(len(nums)):
            if nums[i] > lar:
                slar = lar
                lar = nums[i]

            elif nums[i] > slar and nums[i] != lar:
                slar = nums[i]

        if slar == float('-inf'):
            return -1


        return slar