class Sol:
    #aaabcdefghbcxyz
    def lengthOfLongestSubstring(self, s: str) -> int:
        lenghth = len(s)
        max_length = 0
        left = 0
        right = 0
        char_set = set()
        substr = ""
        while right < lenghth:
            if s[right] not in char_set:
                char_set.add(s[right])
                right += 1
                if len(char_set) > max_length:
                    max_length = len(char_set)
                    substr = s[left:right]
            else:
                char_set.remove(s[left])
                left += 1
        return max_length, substr
    

print(Sol().lengthOfLongestSubstring("abcdefghbcxyz"))
