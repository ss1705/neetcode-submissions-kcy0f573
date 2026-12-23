class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_area = 0
        size = len(heights)
        l, r = 0, size - 1 

        while l < r:
            area = min(heights[l], heights[r]) * (r - l)

            if heights[l] < heights[r]:
                l += 1

            else:
                r -= 1

            if area > max_area:
                max_area = area
    
        return max_area      