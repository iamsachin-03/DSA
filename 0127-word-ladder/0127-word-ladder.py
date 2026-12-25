# ============================================================
# PROBLEM: Word Ladder (Leetcode 127)
# ============================================================
# INTUITION:
#   Think of each word as a NODE in a graph.
#   Two words are connected by an EDGE if they differ by exactly
#   one character.
#
#   "hit" → "hot" → "dot" → "dog" → "cog"
#    ↑        ↑       ↑       ↑       ↑
#   nodes connected by single-char-change edges
#
#   We need the SHORTEST path from beginWord to endWord.
#   Shortest path in unweighted graph = BFS. ✓
#
# KEY CHALLENGE:
#   We never explicitly build the graph.
#   Instead, for each word, we generate all possible
#   1-character variations and check if they exist in wordList.
#
#   "hit" → try changing each position:
#     pos 0: ait, bit, cit ... zit  → any in wordList?
#     pos 1: hat, hbt, hct ... hzt  → "hot" is in wordList! ✓
#     pos 2: hia, hib, hic ... hiz  → any in wordList?
#
# WHY BFS GUARANTEES SHORTEST PATH:
#   BFS explores words level by level.
#   Level 1 = all words reachable in 1 transformation from beginWord
#   Level 2 = all words reachable in 2 transformations ... and so on
#   First time we reach endWord = shortest path. ✓
#
# TIME:  O(N * L * 26)  N=wordList size, L=word length
# SPACE: O(N)           visited set + queue
# ============================================================

from collections import deque
from typing import List

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        # ── Step 1: Quick exit if endWord not reachable ────────
        # If endWord isn't in wordList, transformation is impossible
        word_set = set(wordList)  # O(1) lookup instead of O(N)
        if endWord not in word_set:
            return 0

        # ── Step 2: BFS setup ──────────────────────────────────
        # Queue stores (current_word, steps_so_far)
        # We start at beginWord with sequence length = 1
        # (problem asks for number of WORDS, not edges, so begin = 1)
        queue = deque([(beginWord, 1)])

        # Track visited words to avoid revisiting
        # (same as dist[] in regular BFS — don't go backwards)
        visited = {beginWord}

        # ── Step 3: BFS — explore word by word ────────────────
        while queue:
            word, steps = queue.popleft()

            # Try changing each character position of current word
            for i in range(len(word)):
                # Replace position i with every letter a-z
                for ch in 'abcdefghijklmnopqrstuvwxyz':

                    # Skip if same character (no change)
                    if ch == word[i]:
                        continue

                    # Form the new candidate word
                    # word[:i] = unchanged left part
                    # word[i+1:] = unchanged right part
                    new_word = word[:i] + ch + word[i+1:]

                    # FOUND endWord → return sequence length
                    if new_word == endWord:
                        return steps + 1

                    # Valid transformation: exists in dict + not visited
                    if new_word in word_set and new_word not in visited:
                        visited.add(new_word)                # mark visited immediately
                        queue.append((new_word, steps + 1))  # explore later

        # ── Step 4: No path found ──────────────────────────────
        return 0