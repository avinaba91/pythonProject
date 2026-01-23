
input="abcbcbeffef"
pat="ff"


def patternFound(input: str, pattern: str):
    start = 0
    patternLen = len(pattern)
    end = start + patternLen
    patternFound = 0
    while end <= len(input):
        newStr = input[start:end]
        if newStr == pattern:
            patternFound += 1
        start += 1
        end += 1
    return patternFound

print(patternFound(input, pat))