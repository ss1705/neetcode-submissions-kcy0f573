class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        f, s = 0, len(numbers)-1

        while f < s:
            if numbers[s] > target - numbers[f]:
                s -= 1
            elif numbers[s] < target - numbers[f]:
                f += 1
            else:
                return [f+1, s+1]