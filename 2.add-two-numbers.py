#
# @lc app=leetcode id=2 lang=python3
#
# [2] Add Two Numbers
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        currL1 = l1
        currL2 = l2
        dummy = ListNode(0)
        tail = dummy
        tens = 0

        while currL1 is not None or currL2 is not None or tens > 0:
            val1 = currL1.val if currL1 else 0
            val2 = currL2.val if currL2 else 0

            result = val1 + val2 + tens
            tens = 0

            if result > 9:
                unit = result % 10
                tens = result // 10
            else:
                unit = result

            tail.next = ListNode(unit)
            tail = tail.next
            if currL1: currL1 = currL1.next
            if currL2: currL2 = currL2.next

        return dummy.next

# @lc code=end

