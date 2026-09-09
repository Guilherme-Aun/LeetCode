#
# @lc app=leetcode id=9 lang=python3
#
# [9] Palindrome Number
#

# @lc code=start
class Solution:
    def isPalindrome(self, x: int) -> bool:
        stringX = str(x)
        invertedX = stringX[::-1]
        if invertedX == stringX:
            return True
        else:
            return False
# @lc code=end

