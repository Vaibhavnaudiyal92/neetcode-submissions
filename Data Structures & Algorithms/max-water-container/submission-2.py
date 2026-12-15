class Solution:
    def maxArea(self, heights: List[int]) -> int:

        area = 0
        max_area = 0
        i = 0
        j = len(heights)-1
        while i<j:

            area = (j-i)*min(heights[i], heights[j])

            if area>max_area:
                max_area = area
            
            if heights[i]<heights[j]:
                i=i+1
            
            else:
                j=j-1
        
        return max_area


        