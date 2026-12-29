class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        num1_int = 0
        unit = 1
        for i in range(len(num1)-1,-1,-1):
            num1_int += (ord(num1[i]) - ord('0'))*unit
            unit *= 10

        num2_int = 0
        unit = 1
        for i in range(len(num2)-1,-1,-1):
            num2_int += (ord(num2[i]) - ord('0'))*unit
            unit *= 10

        # print(num1_int, num2_int)
        res_str = ""
        res_int = num1_int*num2_int

        if res_int == 0:
            return '0'

        while res_int > 0:
            remain = res_int%10
            res_int //= 10
            res_str += chr(remain + ord('0')) 

        return res_str[::-1]