class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        ans =[]
        
        left =1
        for x in nums:
            ans.append(left)
            left *= x
        
        right = 1
        for i in range(len(nums)-1,-1,-1):
            ans[i] *= right
            right*= nums[i]
        
        return ans