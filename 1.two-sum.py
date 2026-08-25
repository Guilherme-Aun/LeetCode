#
# @lc app=leetcode id=1 lang=python3
#
# [1] Two Sum
#

# @lc code=start
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i in range(len(nums)- 1):
            baseValue = nums[i]
            if nums[i+1]:
                for filteredIndex in range(i+1, len(nums)):
                    if filteredIndex:
                        currentValue = nums[filteredIndex]
                        if (baseValue + currentValue) == target:
                            return [i,filteredIndex]
        
# @lc code=end

