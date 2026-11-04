class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [0] * len(nums)
        before = [1] * len(nums)
        after = [1] * len(nums)
        for i in range(1,len(nums)):
            before[i] = before[i-1] * nums[i-1]
        for i in range(len(nums)-2,-1,-1):
            after[i] = after[i+1] * nums[i+1]

        for i in range(len(nums)):
            output[i] = before[i] * after[i]

        return output