class Solution:
    def countBits(self, n: int) -> List[int]:
        def count_the_one(string):
            count = 0
            for char in string:
                if char == '1':
                    count += 1
            
            return count

        res = []
        for i in range(n+1):
            binary = bin(i)
            res.append(count_the_one(str(bin(i))))
        
        return res