class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while True:
            if n == 1:
                break

            if n in seen:
                return False
            seen.add(n)

            total = 0
            while n > 0:
                remain = (n%10)**2
                n //= 10
                total += remain
            n = total
        
        return True
