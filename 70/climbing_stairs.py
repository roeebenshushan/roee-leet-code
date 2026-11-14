class Solution:
    def climbStairs(self, n: int) -> int:
        previous = 0
        current = 1
        
        for _ in range(n):
            previous, current = current, current + previous
        
        return current
