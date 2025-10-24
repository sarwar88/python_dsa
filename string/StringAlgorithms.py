from collections import Counter, defaultdict
from functools import reduce

class StringAlgorithms:

    def reverse_string(self, s):
        return s[::-1]
    

    def reverse_string_recursive(self, s):
        if len(s) <= 1:
            return s
        return self.reverse_string_recursive(s[1:]) + s[0]

    def is_rotated(self, s1, s2):
        if len(s1) != len(s2):
            return False
        return s2 in (s1 + s1)

    def is_palindrome_simple(self, s):
        return s == s[::-1]

    def is_palindrome(self, s):
        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return False
            left += 1
            right -= 1
        return True

    def is_subsequence(self, s1: str, s2: str) -> bool:
        i = j = 0
        while i < len(s1) and j < len(s2):
            if s1[i] == s2[j]:
                i += 1
            j += 1
        return i == len(s1)

    def are_anagrams(self, s1: str, s2: str) -> bool:
        return Counter(s1) == Counter(s2)

    def char_frequency_counter(self, s):
        return Counter(s)

    def char_frequency_dict(self, s):
        freq = {}
        for char in s:
            freq[char] = freq.get(char, 0) + 1
        return freq

    def char_frequency_defaultdict(self, s):
        freq = defaultdict(int)
        for char in s:
            freq[char] += 1
        return freq

    def leftmost_repeating_char(self, s):
        index_map = {}
        left_most = float('inf')
        for i, char in enumerate(s):
            if char in index_map:
                left_most = min(left_most, index_map[char])
            else:
                index_map[char] = i
        return left_most if left_most != float('inf') else -1

    def leftmost_repeating_char_counter(self, s):
        freq = Counter(s)
        for i, char in enumerate(s):
            if freq[char] > 1:
                return i
        return -1

    def leftmost_non_repeating_char(self, s):
        freq_map = {}
        for char in s:
            freq_map[char] = freq_map.get(char, 0) + 1
        for i, char in enumerate(s):
            if freq_map[char] == 1:
                return i
        return -1

    def leftmost_non_repeating_char_counter(self, s):
        freq_map = Counter(s)
        for i, char in enumerate(s):
            if freq_map[char] == 1:
                return i
        return -1

    def reverse_words(self, s):
        return " ".join(s.split()[::-1])

    def reverse_words_in_place(self, s):
        s = list(s[::-1])
        start = 0
        for i in range(len(s) + 1):
            if i == len(s) or s[i] == ' ':
                s[start:i] = s[start:i][::-1]
                start = i + 1
        return "".join(s)

    def reverse_words_reduce(self, s):
        return reduce(lambda x, y: y + " " + x, s.split())


def main():
    algo = StringAlgorithms()

    print("Reverse String:", algo.reverse_string("Hello"))
    print("Reverse String (Recursive):", algo.reverse_string_recursive("Hello"))

    print("Is Rotated:", algo.is_rotated("waterbottle", "erbottlewat"))

    print("Palindrome (Simple):", algo.is_palindrome_simple("racecar"))
    print("Palindrome (Iterative):", algo.is_palindrome("hello"))

    print("Is Subsequence (abc in ahbgdc):", algo.is_subsequence("abc", "ahbgdc"))
    print("Are Anagrams:", algo.are_anagrams("listen", "silent"))

    print("Char Frequency Counter:", algo.char_frequency_counter("banana"))
    print("Char Frequency Dict:", algo.char_frequency_dict("banana"))
    print("Char Frequency Defaultdict:", dict(algo.char_frequency_defaultdict("banana")))

    print("Leftmost Repeating Char:", algo.leftmost_repeating_char("leeksforgeeks"))
    print("Leftmost Repeating Char (Counter):", algo.leftmost_repeating_char_counter("Leeksforgeeks"))

    print("Leftmost Non-Repeating Char:", algo.leftmost_non_repeating_char("geeksforgeeks"))
    print("Leftmost Non-Repeating Char (Counter):", algo.leftmost_non_repeating_char_counter("geeksforgeeks"))

    sentence = "Hello world this is Python"
    print("Reverse Words:", algo.reverse_words(sentence))
    print("Reverse Words In-Place:", algo.reverse_words_in_place(sentence))
    print("Reverse Words (Reduce):", algo.reverse_words_reduce(sentence))


if __name__ == "__main__":
    main()
