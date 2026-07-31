# Palindrome Number

## Problem
Determine whether a given integer is a palindrome. A palindrome reads the same forward and backward.


## Solution

python
class Solution:
    def isPalindrome(self, x):
        if x < 0:
            return False

        og = x
        rev = 0

        while x > 0:
            digit = x % 10
            rev = rev * 10 + digit
            x //= 10

        return og == rev
