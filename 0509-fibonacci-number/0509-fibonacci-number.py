class Solution:
    def fib(self, n: int) -> int:
        # Base Cases
        if n == 0:
            return 0
        if n == 1:
            return 1
        
        # Initialize base values
        a, b = 0, 1  # F(0) = 0, F(1) = 1
        
        # Compute Fibonacci iteratively
        for _ in range(2, n + 1):
            a, b = b, a + b  # Shift values to compute the next Fibonacci number
        
        return b  # Final computed value is F(n)
        