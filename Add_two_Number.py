"""
LeetCode Problem: Add Two Numbers
Problem Number: 2

You are given two non-empty linked lists representing two non-negative integers.
The digits are stored in reverse order, and each node contains a single digit.
Add the two numbers and return the sum as a linked list.

Example:
Input: l1 = [2,4,3], l2 = [5,6,4]
Output: [7,0,8]

Explanation:
342 + 465 = 807

Approach:
Use a dummy node to build the result linked list.
Traverse both linked lists simultaneously while keeping track of the carry.
At each step:
- Add the current digits and the carry.
- Create a new node with (sum % 10).
- Update the carry using (sum // 10).
Continue until both lists are exhausted and no carry remains.
"""
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1, l2):
        m = ListNode()
        current = m
        carry = 0
        while l1 or l2 or carry:
            x = l1.val if l1 else 0
            y = l2.val if l2 else 0
            total = x + y + carry
            carry = total // 10
            current.next = ListNode(total % 10)
            current = current.next
            if l1:
                l1 = l1.next
            if l2:
                l2 = l2.next
        return m.next
