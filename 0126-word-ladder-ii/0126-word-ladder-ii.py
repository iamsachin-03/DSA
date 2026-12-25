from collections import defaultdict, deque
class Solution:
    def findLadders(self, beginWord: str, endWord: str, wordList: List[str]) -> List[List[str]]:
        # --------------------------------------------------
        # STEP 1: Prepare the dictionary.
        # --------------------------------------------------
        # Use a set for O(1) average-time word lookup.
        wordSet = set(wordList)

        # If destination is unavailable, no transformation exists.
        if endWord not in wordSet:
            return []

        # beginWord is our starting point, not a word to discover again.
        wordSet.discard(beginWord)

        # ----------------------------------------------------------------------------------------
        # STEP 2: Initialize BFS structures.
        # ----------------------------------------------------------------------------------------

        # Queue stores words waiting to be explored.
        queue = deque([beginWord])

        # Distance represents the minimum number of transformations required to reach each word from beginWord.
        # beginWord has distance 0 because no transformation is needed.
        distance = {beginWord: 0}

        # parents[word] stores ALL previous words that can reach this word using a shortest path.
        # defaultdict(list) allows multiple shortest parents.
        parents = defaultdict(list)

        # Stores the shortest distance to endWord once discovered.
        # None means we have not found the destination yet.
        endDistance = None

        # --------------------------------------------------
        # STEP 3: BFS to find shortest distances and all parents.
        # --------------------------------------------------
        while queue:

            currentWord = queue.popleft()
            # Current word's shortest distance from beginWord.
            currentDistance = distance[currentWord]

            # Once we know the shortest distance to endWord,
            # we don't need to expand words at that distance or beyond.
            # However, we must finish processing the previous level
            # so that ALL shortest parents of endWord are collected.
            if endDistance is not None and currentDistance >= endDistance:
                continue

            # Convert string to list to modify individual characters.
            word = list(currentWord)

            # Try changing every character position.
            for i in range(len(word)):
                # Save the original character for restoration.
                originalChar = word[i]

                # Try every lowercase English letter.
                for char in 'abcdefghijklmnopqrstuvwxyz':
                    # No transformation if the character stays unchanged.
                    if char == originalChar:
                        continue

                    # Generate a possible neighboring word.
                    word[i] = char
                    newWord = ''.join(word)

                    # Ignore words that are not in the dictionary.
                    if newWord not in wordSet:
                        continue

                    # Distance to this neighbor through currentWord.
                    newDistance = currentDistance + 1
                    # --------------------------------------------------
                    # CASE 1: First time discovering this word.
                    # --------------------------------------------------
                    if newWord not in distance:

                        # Record its shortest known distance.
                        distance[newWord] = newDistance

                        # currentWord is its first shortest parent.
                        parents[newWord].append(currentWord)
                        # print("parents list is", parents)

                        # We discovered the destination.
                        # Remember its shortest distance.
                        if newWord == endWord:
                            endDistance = newDistance

                        # Add the word for further BFS exploration.
                        queue.append(newWord)

                    # --------------------------------------------------
                    # CASE 2: Another shortest path reaches this word.
                    # --------------------------------------------------
                    elif distance[newWord] == newDistance:
                        # Do NOT discard this connection!
                        # Another word at the previous BFS level can also be a shortest parent.
                        # This is essential because we need ALL shortest transformation sequences.
                        parents[newWord].append(currentWord)

                # Restore the original character before moving to the next character position.
                word[i] = originalChar

        # If BFS never discovered endWord, no valid path exists.
        if endWord not in distance:
            return []

        # --------------------------------------------------
        # STEP 4: Backtrack from endWord to beginWord.
        # --------------------------------------------------
        result = []

        # We construct paths backwards, starting from endWord.
        path = [endWord]

        def backtrack(currentWord):
            # Base case:
            # Reaching beginWord means we have constructed
            # One complete shortest path in reverse order.
            if currentWord == beginWord:
                # Copy the path because it will be modified during subsequent backtracking.
                result.append(path[::-1])
                return

            # Explore every shortest parent of currentWord.
            for parent in parents[currentWord]:
                # Move one step backward in the transformation.
                path.append(parent)
                # Continue reconstructing the path.
                backtrack(parent)
                # Backtrack:
                # Remove this parent so we can explore another possible shortest path.
                path.pop()

        # Start reconstructing from the destination.
        backtrack(endWord)

        return result