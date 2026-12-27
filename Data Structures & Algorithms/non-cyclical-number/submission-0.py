class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while True:
            if n == 1:
                break

            if n in seen:
                return False
            seen.add(n)

            str_n = str(n)
            total = 0
            for str_num in str_n:
                num = int(str_num)**2
                total += num
            n = total
        
        return True
