class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        res=[-1]*len(nums)
        stack=[]
        for i in range(len(nums)*2):
            while stack and nums[stack[-1]]<nums[i%len(nums)]:
                res[stack.pop()]=nums[i%len(nums)]
            if i<len(nums):
                stack.append(i)
        return res

