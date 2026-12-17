class Solution:
    def findErrorNums(self, nums: List[int]) -> List[int]:
        n = len(nums)
    
        # Step 1: Find the duplicated number
        seen = set()
        duplicate = 0
        for num in nums:
            if num in seen:
                duplicate = num
                break
            seen.add(num)
        
        # Step 2: Find the missing number
        expected_sum = n * (n + 1) // 2
        actual_sum = sum(nums)
        missing = expected_sum - actual_sum + duplicate
        
        return [duplicate, missing]
            