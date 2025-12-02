#Longest Substring Without Repeating Characters

def length_of_longest_substring(s: str) -> int:
    max_length = 0
    l = 0
    char_array = []
    for r in range(len(s)):
        while s[r] in char_array:
            char_array.remove(s[l])
            l += 1
        char_array.append(s[r])
        max_length = max(max_length, r - l + 1)
    return max_length



print(length_of_longest_substring("abcbabcbb"))  # Output: 3
        