class Solution:
    def calculateTax(self, brackets: list[list[int]], income: int) -> float:
        # Total tax payable across all tax brackets.
        totalTax = 0.0

        # Cumulative income already covered by previous brackets.
        # The first bracket starts from $0.
        previousUpper = 0

        # Process brackets from the lowest to the highest.
        for upper, percent in brackets:

            # No income remains to be taxed.
            # Since brackets are sorted, we can stop immediately.
            if previousUpper >= income:
                break

            # Determine the effective end of the current bracket.
            #
            # If income is greater than upper:
            #   The entire bracket is taxable.
            #
            # If income is less than upper:
            #   Only the income earned up to 'income' is taxable.
            taxableUpper = min(income, upper)

            # The current bracket covers income from previousUpper
            # up to taxableUpper.
            #
            # Subtracting previousUpper prevents us from taxing the
            # income that was already handled by earlier brackets.
            taxableIncome = taxableUpper - previousUpper

            # Convert the percentage into a fraction and calculate
            # tax only on the income belonging to this bracket.
            totalTax += taxableIncome * (percent / 100)

            # Update the boundary for the next bracket.
            previousUpper = upper

        return totalTax
        