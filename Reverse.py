"""
LeetCode Problem: Reverse Integer
Problem Number: 7

Given a signed 32-bit integer x, return x with its digits reversed.

If reversing x causes the value to go outside the signed 32-bit integer
range [-2^31, 2^31 - 1], return 0.

Approach:
- Store the sign of the number.
- Work with the absolute value.
- Extract the last digit using modulo (%).
- Build the reversed number digit by digit.
- Check for 32-bit integer overflow before adding each digit.
- Restore the original sign and return the result.
"""

class Solution:
    def reverse(self, x: int) -> int:
        Max = 2**31 - 1
        Min = -2**31
        is_negative = x < 0
        number = abs(x)
        reversed_number = 0
        while number:
            last_digit = number % 10
            number //= 10
            if reversed_number > (Max - last_digit) // 10:
                return 0
            reversed_number = reversed_number * 10 + last_digit
        if is_negative:
            reversed_number = -reversed_number
        if reversed_number < Min or reversed_number > Max:
            return 0
        return reversed_number
