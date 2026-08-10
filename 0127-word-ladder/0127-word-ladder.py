from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:

        wordSet = set(wordList)

        # End word must exist
        if endWord not in wordSet:
            return 0

        queue = deque([(beginWord, 1)])

        while queue:

            word, steps = queue.popleft()

            # Try changing every character
            for i in range(len(word)):

                for ch in "abcdefghijklmnopqrstuvwxyz":

                    new_word = word[:i] + ch + word[i+1:]

                    # Found the target
                    if new_word == endWord:
                        return steps + 1

                    # Valid and not visited
                    if new_word in wordSet:

                        wordSet.remove(new_word)

                        queue.append((new_word, steps + 1))

        return 0