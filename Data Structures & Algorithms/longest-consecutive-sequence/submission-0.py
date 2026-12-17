class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)
        max_length = 0

        for x in num_set:
            if x-1 not in num_set:
                seq_length = 1
                
                while x+1 in num_set:
                    x += 1
                    seq_length += 1
            
                if seq_length > max_length:
                    max_length = seq_length

        return max_length