#
# @lc app=leetcode id=3 lang=python3
#
# [3] Longest Substring Without Repeating Characters
#

# @lc code=start
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        currentSequence = []
        maxLength = 0

        for letter in s:
            currentLetter = letter
            if currentLetter in currentSequence:
                firstRepeatedLetterIndex = currentSequence.index(currentLetter)
                currentSequence = currentSequence[firstRepeatedLetterIndex + 1:]

            currentSequence.append(currentLetter)

            if len(currentSequence) > maxLength:
                maxLength = len(currentSequence)

        return maxLength

# @lc code=end

