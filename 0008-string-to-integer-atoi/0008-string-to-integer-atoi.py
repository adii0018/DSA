
class Solution:
    def myAtoi(self, s):
        i = 0
        n = len(s)

        # Skip leading spaces
        while i < n and s[i] == ' ':
            i += 1

        # Check sign
        sign = 1
        if i < n and s[i] == '-':
            sign = -1
            i += 1
        elif i < n and s[i] == '+':
            i += 1

        # Convert digits
        num = 0
        INT_MAX = 2**31 - 1
        INT_MIN = -(2**31)

        while i < n and s[i].isdigit():
            digit = ord(s[i]) - ord('0')
            num = num * 10 + digit

            result = sign * num

            if result > INT_MAX:
                return INT_MAX

            if result < INT_MIN:
                return INT_MIN

            i += 1

        return sign * num
