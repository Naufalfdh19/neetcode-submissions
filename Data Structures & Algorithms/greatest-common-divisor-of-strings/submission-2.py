class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        string = str1 if len(str1) <= len(str2) else str1
        
        res = ""
        for i in range(1,len(string)+1):
            substring = string[:i]
            str1_div = len(str1)//len(substring)
            str2_div = len(str2)//len(substring)

            # print(substring, str1_div, str2_div)
            # print(substring*str1_div, substring*str2_div)

            if substring*str1_div == str1 and substring*str2_div == str2:
                res = substring

        return res
