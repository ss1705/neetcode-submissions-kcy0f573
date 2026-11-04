class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [0] * len(nums)
        total_product = 1
        zero_count = 0
        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                total_product *= num

        if zero_count >= 2:
                return output

        for i, num in enumerate(nums):

            if zero_count == 0:
                output[i] = total_product // num

            elif zero_count == 1:
                if num == 0:
                    output[i] = total_product

        return output