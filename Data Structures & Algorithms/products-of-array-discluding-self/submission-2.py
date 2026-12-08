class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        before = [1]
        after = [1]
        for i in range(1, len(nums)):
            before.append(nums[i - 1] * before[i - 1])
            after.append(nums[len(nums) - i] * after[i - 1]) 
        
        final = []
        for i in range(len(nums)):
            final.append(before[i] * after[len(nums) - 1 - i])
        return final