class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l, r = 0, len(heights) - 1
        res = float('-inf')

        while l < r:
            width = r - l
            left, right = heights[l], heights[r]

            height = min(left, right)
            area = width * height

            if area > res:
                res = area

            if left > right:
                r -= 1
            else:
                l += 1

        return res 
            
        