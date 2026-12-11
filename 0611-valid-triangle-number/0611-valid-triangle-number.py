class Solution:
    def triangleNumber(self, nums: list[int]) -> int:
        '''
        # Brute Force
        n = len(nums)
        count = 0

        for i in range(n):
            for j in range(i + 1, n):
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
            