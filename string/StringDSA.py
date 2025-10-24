from collections import Counter
from functools import reduce

def reverse_string(str):
    return str[::-1]

def reverse_string_dsa(str):
    charlist = list(str)
    left ,right = 0,len(charlist)-1
    while left < right:
        charlist[left],charlist[right] = charlist[right],charlist[left]
        left += 1
        right -= 1
    return ''.join(charlist)

def reverse_string_recursively(str):
    if len(str) <= 1:
        return str
    return reverse_string_recursively(str[1:])+str[0]

def is_palindrum(str):
    return str == str[::-1]

def is_palindrom_dsa(str):
    if len(str) < 3:
        return False
    left , right = 0,len(str)-1
    while left < right:
        if str[left] != str[right] :
            return False
        left += 1 
        right -= 1
    return True

def is_anagram(str1,str2):
    """
        ✅ Problem Statement
        Two strings are anagrams if they contain the same characters in the same 
        frequency, but possibly in different order.
    """
    return Counter(str1) == Counter(str2)

def count_char_freq(str):
    return Counter(str)

def reverse_words_in_string(s):
    return ' '.join(s.split()[::-1])

def reverese_words_reduce(str):
    return reduce(lambda x,y : y+' '+x,str.split())

def longest_unique_substring(str):

    left , right = 0,0
    max_length , startIndex = 0,0
    char_index = {}
    for right, ch in enumerate(str):
        if ch in char_index and char_index[ch] >= left:
            left = char_index[ch]+1
        char_index[ch] = right
        if right-left+1 > max_length:
            max_length = right-left+1
            startIndex = left
    return str[startIndex:startIndex+max_length]









if __name__ =='__main__':
    print('reverse_string:: ',reverse_string('geeksforgeeks'))
    print('reverse_string_dsa:: ',reverse_string_dsa('geeksforgeeks'))
    print('reverse_string_recursively:: ',reverse_string_recursively('geeksforgeeks'))
    print('is string is palindrom is_palindrum:  ',is_palindrum("racecar"))  # Output: True
    print('is string is palindrom is_palindrum:  ', is_palindrom_dsa("hello"))    # Output: False
    print('is string is anagaram is_anagram:  ', is_anagram("listen",'silent'))    # Output: True
    print('is string is anagaram is_anagram:  ', count_char_freq("listen"))    # Output: True
    print('words aftere reversing :',reverse_words_in_string('Hello World'))
    print('words aftere reversing using reduce:',reverese_words_reduce('Hello World'))
    print('longest unique substring :',longest_unique_substring('abcabcbb'))