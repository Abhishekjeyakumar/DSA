class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        l = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[i],nums[l] = nums[l],nums[i]
                l=l+1
        