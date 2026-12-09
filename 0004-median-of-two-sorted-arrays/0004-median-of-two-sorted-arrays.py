class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):     # logically clear
        '''
        # Brute Force
        # Time: O(m+n)
        # Space: O(m+n)
        m, n = len(nums1), len(nums2)

        merged = []
        i = j = 0

        # Merge both sorted arrays
        while i < m and j < n:
            if nums1[i] <= nums2[j]:
                merged.append(nums1[i])
                i += 1
            else:
                merged.append(nums2[j])
                j += 1

        # Add remaining elements
        merged.extend(nums1[i:])
        merged.extend(nums2[j:])

        total = len(merged)

        if total % 2 == 1:
            return float(merged[total // 2])

        return (merged[total // 2 - 1] +
                merged[total // 2]) / 2.0
        '''
        # Always binary search on the smaller array
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m, n = len(nums1), len(nums2)

        low, high = 0, m

        # Number of elements required in the left half
        half = (m + n + 1) // 2

        while low <= high:

            # Partition positions
            i = (low + high) // 2
            j = half - i

            # Boundary elements of both partitions
            Aleft = float('-inf') if i == 0 else nums1[i - 1]
            Aright = float('inf') if i == m else nums1[i]

            Bleft = float('-inf') if j == 0 else nums2[j - 1]
            Bright = float('inf') if j == n else nums2[j]

            # Check whether the partition is valid
            if Aleft <= Bright and Bleft <= Aright:

                # Odd total: median is maximum of left half
                if (m + n) % 2 == 1:
                    return max(Aleft, Bleft)

                # Even total: average of middle two elements
                return (max(Aleft, Bleft) +
                        min(Aright, Bright)) / 2.0

            # Too many elements from nums1 in the left half
            elif Aleft > Bright:
                high = i - 1

            # Too few elements from nums1 in the left half
            else:
                low = i + 1

        return 0.0