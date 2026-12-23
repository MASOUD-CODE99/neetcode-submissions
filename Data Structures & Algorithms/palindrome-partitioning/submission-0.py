class Solution:

    def is_palindrome(self, s, left, right):
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    def partition(self, s: str) -> List[List[str]]:
        res, curSet = [], []

        def bt(start):
            if start == len(s):
                res.append(curSet.copy())
                return

            for i in range(start, len(s)):
                if self.is_palindrome(s, start, i):
                    curSet.append(s[start:i + 1])   
                    bt(i + 1)                       
                    curSet.pop()                    

        bt(0)
        return res