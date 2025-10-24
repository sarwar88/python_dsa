
from collections import Counter

def reverse_string(s):
    return s[::-1]

print(reverse_string("Hello"))  # Output: "olleH"

def is_rotated(s1, s2):
    if len(s1) != len(s2):
        return False  # Lengths must be equal for rotation

    return s2 in (s1 + s1)  # Check if s2 appears in s1 concatenated with itself

# Example Usage
s1 = "waterbottle"
s2 = "erbottlewat"
print(is_rotated(s1, s2))  # Output: True

def is_palindrome(s):
    return s == s[::-1]  # Reverse and compare

print(is_palindrome("racecar"))  # Output: True
print(is_palindrome("hello"))    # Output: False

def is_palindrome(s):
    left, right = 0, len(s) - 1

    while left < right:
        if s[left] != s[right]:  # Mismatch found
            return False
        left += 1
        right -= 1

    return True

print(is_palindrome("racecar"))  # Output: True
print(is_palindrome("hello"))    # Output: False

def is_subsequence(s1: str, s2: str) -> bool:
    """
        ✅ Problem Statement:
            Given two strings s1 and s2, check if s1 is a subsequence of s2.
            A string s1 is a subsequence of s2 if all characters of s1 appear 
            in s2 in the same order, but not necessarily consecutively.
    """
    i = j = 0
    while i < len(s1) and j < len(s2):
        if s1[i] == s2[j]:
            i += 1
        j += 1
    return i == len(s1)

print(is_subsequence("abc", "ahbgdc"))   # ✅ True
print(is_subsequence("axc", "ahbgdc"))   # ❌ False
print(is_subsequence("", "anystring"))   # ✅ True (Empty string is a subsequence of any string)
print(is_subsequence("abc", ""))         # ❌ False




def are_anagrams(s1: str, s2: str) -> bool:
    """
        ✅ Problem Statement
        Two strings are anagrams if they contain the same characters in the same 
        frequency, but possibly in different order.
    """
    return Counter(s1) == Counter(s2)


s1 = "listen"
s2 = "silent"
# Output: True

from collections import Counter
def char_frequency(s):
    return Counter(s)

print(char_frequency("banana"))  # Output: {'b': 1, 'a': 3, 'n': 2}


def char_frequency(s):
    freq = {}
    for char in s:
        freq[char] = freq.get(char, 0) + 1
    return freq

print(char_frequency("banana"))  # Output: {'b': 1, 'a': 3, 'n': 2}

from collections import defaultdict

s = "banana"
freq = defaultdict(int)

for char in s:
    freq[char] += 1

print(dict("banana"))  # {'b': 1, 'a': 3, 'n': 2}

def leftmost_repeating_char(s) :
    index_map = {}
    left_most = float('inf')
    for i , char in enumerate(s) :
        if char in index_map :
            left_most = min(left_most,index_map[char])
        else:
            index_map[char] = i
    return left_most if left_most != float('inf') else -1
# Example Usage
s = "leeksforgeeks"
print(leftmost_repeating_char(s))  # Output: 0 (Character 'g' repeats first)

from collections import Counter


def leftmost_repeating_char_counter(s):

    freq = Counter(s)
    for i , char in enumerate(s) :
        if freq[char] > 1:
            return i
    return -1
s = "Leeksforgeeks"
print(leftmost_repeating_char(s))  # Output: 0 ('g' repeats first)



def leftmost_non_repeating_char(s):

    freq_map = {}  # Step 1: Store character frequencies
    for char in s:
        freq_map[char] = freq_map.get(char, 0) + 1
    # Step 2: Find the first character with frequency = 1
    for i, char in enumerate(s):
        if freq_map[char] == 1:
            return i
    return -1  # No non-repeating character found

# Example Usage
s = "geeksforgeeks"
print(leftmost_non_repeating_char(s))  # Output: 5 ('f' is first unique)

from collections import Counter
def left_most_non_repeating_char(s):
    freq_map = Counter(s)
    for i , char in enumerate(s):
        if freq_map[char] == 1 :
            return i
    return -1

s = "geeksforgeeks"
print(leftmost_non_repeating_char(s))  # Output: 5 ('f' is first unique)

def reverse_words(s):
    return " ".join(s.split()[::-1])  # Split into words, reverse, and join

# Example Usage
s = "Hello world this is Python"
print(reverse_words(s))  # Output: "Python is this world Hello"

def reverse_words_in_place(s):
    # Step 1: Reverse entire string
    s = list(s[::-1])

    # Step 2: Reverse each word individually
    start = 0
    for i in range(len(s) + 1):
        if i == len(s) or s[i] == ' ':  # End of word or string
            s[start:i] = s[start:i][::-1]  # Reverse the word
            start = i + 1

    return "".join(s)

# Example Usage
s = "Hello world this is Python"
print(reverse_words_in_place(s))  # Output: "Python is this world Hello"

from functools import reduce

def reverse_words(s):
    return reduce(lambda x, y: y + " " + x, s.split())

# Example Usage
s = "Hello world this is Python"
print(reverse_words(s))  # Output: "Python is this world Hello"









