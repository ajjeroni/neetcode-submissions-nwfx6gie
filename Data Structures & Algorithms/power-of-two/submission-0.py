class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        power = 0
        num = 1
        while num < n:
            num = 2 ** power
            power += 1
        
        return True if num == n else False
        