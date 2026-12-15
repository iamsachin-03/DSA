class Solution:
    def triangleNumber(self, nums):
        '''
        # Brute Force
        # Time: (O(n^3)), plus (O(nlogn)) for sorting

        n = len(nums)
        count = 0

        for i in range(n-2):
            for j in range(i + 1, n-1):
                for k in range(j + 1, n):

                    a, b, c = sorted(
                        [nums[i], nums[j], nums[k]]
                    )

                    if a + b > c:
                        count += 1

        return count
        '''
    
        nums.sort()
        n = len(nums)
        count = 0

        for k in range(n - 1, 1, -1):
            i = 0
            j = k - 1

            while i < j:
                if nums[i] + nums[j] > nums[k]:
                    count += j - i
                    j -= 1
                else:
                    i += 1

        return count
    
            