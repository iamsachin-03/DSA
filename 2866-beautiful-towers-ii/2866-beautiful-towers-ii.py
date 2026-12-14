class Solution:
    def maximumSumOfHeights(self, heights: List[int]) -> int:
        '''
        n = len(maxHeights)
        max_sum = 0

        for peak in range(n):
            heights = [0] * n
            
            # Set peak to maximum allowed height
            heights[peak] = maxHeights[peak]

            # Build left side
            for i in range(peak - 1, -1, -1):
                heights[i] = min(maxHeights[i], heights[i + 1])

            # Build right side
            for i in range(peak + 1, n):
                heights[i] = min(maxHeights[i], heights[i - 1])

            max_sum = max(max_sum, sum(heights))

        return max_sum

        '''
        n = len(heights)

        # left[i] stores the maximum possible sum of tower heights
        # from index 0 to i, assuming index i is the peak.
        left = [0] * n

        # right[i] stores the maximum possible sum of tower heights
        # from index i to n-1, assuming index i is the peak.
        right = [0] * n

        # Stack stores indices, not heights.
        # Their corresponding heights remain strictly increasing
        # from the bottom of the stack to the top.
        stack = []

        # =====================================================
        # PASS 1: Calculate the maximum contribution from LEFT.
        # =====================================================

        for i in range(n):
            # Remove all previous towers whose heights are
            # greater than OR equal to the current tower.
            #
            # We need the nearest PREVIOUS STRICTLY SMALLER tower.
            #
            # Equal heights are also removed because they can
            # belong to the same plateau as the current tower.
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()

            # After popping:
            # - If stack is not empty, its top is the nearest
            #   previous index with a strictly smaller height.
            # - If stack is empty, no such previous index exists.
            if stack:
                previousSmallerIndex = stack[-1]
                # The segment from previousSmallerIndex + 1 to i can have height = heights[i].
                #
                # Number of towers in this segment: i - previousSmallerIndex
                #
                # Contribution of this segment: heights[i] * (i - previousSmallerIndex)
                #
                # Everything before previousSmallerIndex has
                # already been calculated in left[previousSmallerIndex].
                left[i] = (left[previousSmallerIndex] + heights[i] * (i - previousSmallerIndex))

            else:
                # No previous smaller tower exists.
                # This means every tower from index 0 to i can be adjusted to heights[i].
                #
                # There are i + 1 towers in this segment.
                left[i] = heights[i] * (i + 1)

            # Push the current index so that it can act as a
            # previous smaller boundary for future indices.
            stack.append(i)

        # =====================================================
        # PASS 2: Calculate the maximum contribution from RIGHT.
        # =====================================================

        # Clear the stack because we are starting a new traversal to find NEXT smaller elements.
        stack.clear()

        # Traverse from right to left.
        for i in range(n - 1, -1, -1):

            # Remove all towers to the right whose heights are
            # greater than OR equal to the current tower.
            #
            # After popping, the stack top (if it exists)
            # will be the nearest NEXT STRICTLY SMALLER tower.
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()

            if stack:
                nextSmallerIndex = stack[-1]

                # The segment from i to nextSmallerIndex - 1 can have height = heights[i].
                #
                # Number of towers in this segment: nextSmallerIndex - i
                #
                # Add the already calculated contribution from nextSmallerIndex onwards.
                right[i] = (right[nextSmallerIndex] + heights[i] * (nextSmallerIndex - i))

            else:
                # No next smaller tower exists.
                # Therefore, every tower from i to n-1 can be adjusted to heights[i].
                #
                # Number of towers = n - i.
                right[i] = heights[i] * (n - i)

            # Push current index for future next-smaller searches.
            stack.append(i)

        # =====================================================
        # PASS 3: Try every index as the peak.
        # =====================================================

        maxSum = 0

        for i in range(n):

            # left[i] includes heights[i].
            # right[i] also includes heights[i].
            #
            # The peak is therefore counted twice.
            # Subtract it once to get the complete mountain sum.
            mountainSum = left[i] + right[i] - heights[i]

            # Keep the maximum sum across all possible peaks.
            maxSum = max(maxSum, mountainSum)

        return maxSum