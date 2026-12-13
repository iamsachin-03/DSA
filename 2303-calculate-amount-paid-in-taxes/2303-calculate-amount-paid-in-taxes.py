class Solution:
    def calculateTax(self, brackets: list[list[int]], income: int) -> float:
        total_tax = 0.0

        for dollar in range(1, income + 1):

            for upper, percent in brackets:

                if dollar <= upper:
                    total_tax += percent / 100
                    break

        return total_tax
        