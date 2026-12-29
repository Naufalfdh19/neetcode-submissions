class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        n, m = len(num1), len(num2)
        
        rows = []    
        level = 0
        for i in range(n-1,-1,-1):
            carry = 0
            temp = ""
            for j in range(m-1,-1,-1):
                curr = int(num1[i])*int(num2[j])+carry
                if curr >= 10:
                    carry = curr//10
                else:
                    carry = 0

                curr %= 10
                temp += str(curr)

            if carry > 0:
                temp += str(carry)
            
            temp = temp[::-1]

            # update data on rows
            # print("temp: ", temp)
            carried = 0
            for k in range(n-i-1,n-i-1+len(temp)):
                if k >= len(rows):
                    rows.append('0')
                curr = int(rows[k])+int(temp[len(temp)-k+n-i-2])+carried
                rows[k] = str(curr%10)
                if curr >= 10:
                    carried = curr//10
                else:
                    carried = 0

            if carried > 0:
                rows.append("1")

        res = ''.join(rows[::-1]).lstrip('0')
   
        return res if res != '' else '0'

# [2,4,4,2]
#    4, 4,  


                

