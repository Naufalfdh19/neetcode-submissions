class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        keypad = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz",
        }

        res = []

        def backtrack(i,bucket):
            if i >= len(digits):
                if len(bucket) > 0:
                    res.append(bucket)
                return

            for char in keypad[digits[i]]:
                backtrack(i+1,bucket+char)

        backtrack(0,"")

        return res