class Solution:
    def trap(self, height: List[int]) -> int:
        
        leftMax = rightMax = total = 0
        left = 0
        right = len(height) - 1

        while left < right:
            if height[left] <= height[right]:
                if leftMax >= height[left]:
                    total += leftMax - height[left]
                else:
                    leftMax = height[left]
                left += 1
            else:
                if rightMax >= height[right]:
                    total += rightMax - height[right]
                else:
                    rightMax = height[right]
                right -= 1
        
        return total
        