class Solution:
        
    def maxSubArray(self, nums: list[int]) -> int:
        def max_crossing_sum(nums, left, mid, right):
            left_sum = float("-inf")
            total = 0

            for i in range(mid, left - 1, -1):
                total += nums[i]
                left_sum = max(left_sum, total)
            
            right_sum = float("-inf")
            total = 0

            for i in range(mid + 1, right + 1):
                total += nums[i]
                right_sum = max(right_sum, total)
            
            return right_sum + left_sum
        
        def max_subarray(nums, left, right):
            if left == right:
                return nums[left]
            
            mid = (left + right) // 2

            left_sum = max_subarray(nums, left, mid)
            right_sum = max_subarray(nums, mid + 1, right)
            cross = max_crossing_sum(nums, left, mid, right)

            return max(left_sum, right_sum, cross)
        
        return max_subarray(nums, 0, len(nums) - 1)
        