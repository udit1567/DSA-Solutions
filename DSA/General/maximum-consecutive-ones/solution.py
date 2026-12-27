class Solution:
    def findMaxConsecutiveOnes(self, nums):
        one = 0
        maxone = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                one +=1

                if one > maxone:
                    maxone = one

            else:
                one =0


        return maxone