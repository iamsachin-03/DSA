class Solution:
    def wordBreak(self, s, wordDict):
        """
        ============================================================
        🧠 PROBLEM INTUITION
        ============================================================
        Generate ALL valid sentences

        ------------------------------------------------------------
        ❌ BRUTE FORCE (ONLY IN COMMENTS)
        ------------------------------------------------------------
        Try all splits → exponential ❌

        ------------------------------------------------------------
        🚀 OPTIMAL (DFS + MEMO)
        ------------------------------------------------------------
        Avoid recomputing same substrings
        """

        word_set = set(wordDict)  # O(1) lookup
        memo = {}

        def dfs(start):
            """
            start → current index in string
            returns → list of valid sentences from this index
            """

            """
            If already computed → return from memo
            """
            if start in memo:
                return memo[start]

            """
            BASE CASE
            """
            if start == len(s):
                return [""]  # empty sentence

            result = []

            """
            Try all possible splits
            """
            for end in range(start + 1, len(s) + 1):

                word = s[start:end]

                if word in word_set:

                    """
                    Solve remaining string
                    """
                    sub_sentences = dfs(end)

                    """
                    Combine current word with results
                    """
                    for sub in sub_sentences:
                        if sub == "":
                            result.append(word)
                        else:
                            result.append(word + " " + sub)

            """
            Store in memo
            """
            memo[start] = result
            return result

        return dfs(0)
            