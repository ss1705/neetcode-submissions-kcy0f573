class Solution:
    def trap(self, height: List[int]) -> int:
        size = len(height)
        water = [0] * size
        total_water = 0
        left_max = [0] * size
        right_max = [0] * size

        left_max[0] = height[0]
        right_max[size-1] = height[size-1]

        for i in range(1, size):
            left_max[i] = max(left_max[i-1], height[i])

        for i in range(size-2, -1, -1):
            right_max[i] = max(height[i], right_max[i+1])

        for i in range(size):
            water[i] = min(left_max[i], right_max[i]) - height[i]
            total_water += water[i]

        return total_water

        

        