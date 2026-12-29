class Solution:
    def lowerBound(self, nums, x):

        start = 0
        end = len(nums) -1
        ans = len(nums)

        while start <= end:

            mid = (start+end)//2

            if nums[mid] >= x:
                ans = mid
                end = mid-1

            else:
                start = mid +1


        return ans

                
                
        


