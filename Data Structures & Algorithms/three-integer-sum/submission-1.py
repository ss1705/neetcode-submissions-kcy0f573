class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        result = []
        nums.sort()

        for i in range(len(nums)-2):
            if i>0 and nums[i] == nums[i-1]:
                continue

            fixed = nums[i]
            l, r = i+1, len(nums)-1

            while l < r:
                if nums[l] + nums[r] > -fixed:
                    r -= 1

                elif nums[l] + nums[r] < -fixed:
                    l += 1

                else:
                    result.append([fixed, nums[l], nums[r]])
                    l += 1
                    r -= 1

                    while l < r and nums[l] == nums[l-1]:
                        l += 1
                    
                    while l < r and nums[r] == nums[r+1]:
                        r -= 1

        return result  