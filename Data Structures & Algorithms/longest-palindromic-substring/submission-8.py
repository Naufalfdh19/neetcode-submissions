class Solution:
    def longestPalindrome(self, s: str) -> str:
        def isPalindrome(s):
            return s == s[::-1]

        queue = deque()
        queue.append(s)

        visited = set()

        while queue:
            curr_s = queue.popleft()

            if curr_s in visited:
                continue
            
            visited.add(curr_s)

            if isPalindrome(curr_s):
                return curr_s
            
            queue.append(curr_s[1:])
            queue.append(curr_s[:-1])





        