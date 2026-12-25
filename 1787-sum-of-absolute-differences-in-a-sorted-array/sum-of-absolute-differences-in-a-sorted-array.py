class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [0] * n
        for i in range(n):
            prefix[i] += nums[i]
            if i > 0:
                prefix[i] += prefix[i-1]
    
        res = [0] * n
        for i in range(n):
            first_half = nums[i] * (i + 1) - prefix[i]
            second_half = prefix[-1] - prefix[i] - nums[i] * (n - 1 - i)
            print(f"{i}: first: {first_half}, second: {second_half}")
            res[i] = first_half + second_half
        
        return res
        
        return res