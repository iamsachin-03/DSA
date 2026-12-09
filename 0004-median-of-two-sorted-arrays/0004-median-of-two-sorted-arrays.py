class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        '''
        # Brute Force
        # OBSERVATION:
        # Both input arrays are sorted.
        # Therefore, we don't need to sort them again.
        # We can merge them efficiently using two pointers.

        m = len(nums1)
        n = len(nums2)

        # i tracks the current element in nums1.
        # j tracks the current element in nums2.
        i = 0
        j = 0

        # Stores the merged sorted array.
        merged = []

        # STEP 1: Merge both arrays.
        # Compare the current elements of both arrays and always pick the smaller one.
        #
        # This guarantees that elements are added to merged in sorted order.
        while i < m and j < n:

            if nums1[i] <= nums2[j]:

                # nums1[i] is smaller or equal.
                # Include it in the merged array.
                merged.append(nums1[i])

                # Move the nums1 pointer forward.
                i += 1

            else:

                # nums2[j] is smaller.
                # Include it in the merged array.
                merged.append(nums2[j])

                # Move the nums2 pointer forward.
                j += 1

        # STEP 2: Add remaining elements.
        #
        # The above loop stops when either array is exhausted.
        # The remaining elements in the other array are already sorted,
        # and all of them are greater than or equal to the elements
        # already added from that array.
        #
        # So we can directly append the remaining elements.
        merged.extend(nums1[i:])
        merged.extend(nums2[j:])

        # STEP 3: Calculate the median.
        total = len(merged)

        # CASE 1: Odd number of elements.
        #
        # Example: [1, 2, 3]
        # Middle index = total // 2 = 1
        # Median = merged[1] = 2
        if total % 2 == 1:

            return float(merged[total // 2])

        # CASE 2: Even number of elements.
        #
        # Example: [1, 2, 3, 4]
        # Middle elements are at indices:
        # total // 2 - 1 = 1
        # total // 2     = 2
        #
        # Median = (2 + 3) / 2 = 2.5
        else:

            mid1 = merged[total // 2 - 1]
            mid2 = merged[total // 2]

            return (mid1 + mid2) / 2.0


        # TIME COMPLEXITY: O(m + n)
        # Every element from both arrays is visited and inserted once.
        # Appending the remaining elements also takes linear time overall.
        #
        # SPACE COMPLEXITY: O(m + n)
        # We create a separate merged array containing all m + n elements.

        '''
        # OBSERVATION 1:
        # Both arrays are sorted, so we can use binary search
        # to find a valid partition instead of merging them.
        #
        # OBSERVATION 2:
        # Always binary search on the smaller array.
        # This minimizes the search space and ensures
        # the overall time complexity is O(log(min(m, n))).

        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1

        m = len(nums1)
        n = len(nums2)

        # We want the left partition to contain half
        # of all elements.
        #
        # For an odd total, the left partition gets one
        # extra element.
        #
        # Example:
        # Total = 5 -> half = 3
        # Total = 4 -> half = 2
        half = (m + n + 1) // 2

        # Binary search range:
        # i represents how many elements we select
        # from nums1 for the left partition.
        #
        # i can range from 0 to m because we may select
        # no elements or all elements from nums1.
        low = 0
        high = m

        while low <= high:

            # Select i elements from nums1.
            # Binary search gives us the candidate partition.
            i = (low + high) // 2

            # The remaining elements required in the left
            # partition must come from nums2.
            #
            # Therefore:
            # i + j = half
            # j = half - i
            j = half - i

            # Identify the four boundary elements.
            #
            # nums1:
            # [ elements on left | elements on right ]
            #
            # nums2:
            # [ elements on left | elements on right ]

            # Largest element on the left side of nums1.
            # If i == 0, there is no element on the left.
            # Use -infinity so boundary comparisons work.
            Aleft = float('-inf') if i == 0 else nums1[i - 1]

            # Smallest element on the right side of nums1.
            # If i == m, there is no element on the right.
            # Use +infinity for the same reason.
            Aright = float('inf') if i == m else nums1[i]

            # Largest element on the left side of nums2.
            Bleft = float('-inf') if j == 0 else nums2[j - 1]

            # Smallest element on the right side of nums2.
            Bright = float('inf') if j == n else nums2[j]

            # OBSERVATION 3 — VALID PARTITION:
            #
            # Both arrays are individually sorted.
            # So we only need to verify these two cross-boundary
            # conditions:
            #
            # 1. Aleft <= Bright
            # 2. Bleft <= Aright
            #
            # If both hold, every element in the combined
            # left partition is <= every element in the right.
            if Aleft <= Bright and Bleft <= Aright:

                # VALID PARTITION FOUND!
                #
                # CASE 1: Odd total number of elements.
                # The left partition has one extra element.
                # Therefore, the largest element on the left
                # is the median.
                if (m + n) % 2 == 1:

                    return max(Aleft, Bleft)

                # CASE 2: Even total number of elements.
                #
                # The median is the average of:
                # - Largest element on the left.
                # - Smallest element on the right.
                else:

                    left_max = max(Aleft, Bleft)
                    right_min = min(Aright, Bright)

                    return (left_max + right_min) / 2.0

            # INVALID PARTITION — CASE 1:
            #
            # Aleft > Bright means we selected too many
            # elements from nums1 for the left partition.
            #
            # Move the partition in nums1 towards the left.
            elif Aleft > Bright:

                high = i - 1

            # INVALID PARTITION — CASE 2:
            #
            # Bleft > Aright means we selected too few
            # elements from nums1 for the left partition.
            #
            # We need to move the partition towards the right.
            else:

                low = i + 1

        # A valid partition always exists for valid inputs.
        # This return is only a defensive fallback.
        return 0.0


        # TIME COMPLEXITY: O(log(min(m, n)))
        # We perform binary search only on the smaller array.
        # Each iteration performs a constant number of operations.
        #
        # SPACE COMPLEXITY: O(1)
        # We use only a fixed number of variables.
        # No merged array or additional data structure is created.
