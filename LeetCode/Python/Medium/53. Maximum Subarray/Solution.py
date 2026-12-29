class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        sum=0
        max=nums[0]
        n=len(nums)
        for num in nums:
            sum+=num
            if sum>max:
                max=sum
            if sum<0:
                sum=0
        return max

        