class Solution:
    def maximumSumOfHeights(self, heights: List[int]) -> int:

        n = len(heights)

        # Stores the maximum mountain sum found so far.
        maxSum = 0

        # Every index can potentially be the peak.
        # Try each possible peak independently.
        for peak in range(n):

            # The peak should retain its original height.
            # Reducing the peak cannot help increase the mountain sum.
            peakHeight = heights[peak]

            # Start the mountain sum with the peak itself.
            currentSum = peakHeight

            # -----------------------------------------
            # Build the left side of the mountain.
            # -----------------------------------------

            # The tower immediately to the left of the peak
            # cannot be taller than the peak.
            previousHeight = peakHeight

            # Move from the peak towards index 0.
            for i in range(peak - 1, -1, -1):

                # We cannot increase the original tower height.
                # Also, the current tower cannot exceed its right neighbor.
                #
                # Taking the minimum satisfies both conditions.
                allowedHeight = min(heights[i], previousHeight)

                # Add this tower's maximum valid height.
                currentSum += allowedHeight

                # This tower becomes the right neighbor constraint
                # for the next tower we process.
                previousHeight = allowedHeight

            # -----------------------------------------
            # Build the right side of the mountain.
            # -----------------------------------------

            # Reset the constraint to the peak height.
            previousHeight = peakHeight

            # Move from the peak towards the last index.
            for i in range(peak + 1, n):

                # The current tower cannot be taller than:
                # 1. Its original height.
                # 2. The tower immediately to its left.
                allowedHeight = min(heights[i], previousHeight)

                # Add the maximum valid height of this tower.
                currentSum += allowedHeight

                # Update the left neighbor constraint
                # for the next tower.
                previousHeight = allowedHeight

            # We now have the maximum possible mountain sum
            # when 'peak' is the chosen peak.
            maxSum = max(maxSum, currentSum)

        return maxSum