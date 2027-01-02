class Solution:
    def addBinary(self, a: str, b: str) -> str:
        res = ""
        r1, r2 = len(a)-1, len(b)-1
        carry = 0
        while r1 >= 0 and r2 >= 0:
            temp = (carry+int(a[r1])+int(b[r2]))
            res += str(temp%2)
            carry = temp//2
            r1-=1
            r2-=1

        while r1 >= 0:
            temp = (carry+int(a[r1]))
            res += str(temp%2)
            carry = temp//2
            r1-=1
        while r2 >= 0:
            temp = (carry+int(b[r2]))
            res += str(temp%2)
            carry = temp//2
            r2-=1

        if carry >= 1:
            res += str(carry)

        return res[::-1]

