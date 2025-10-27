def longest_palindrome(s):
    if not s:
        return ""
    
    start, end = 0, 0

    def expand_from_center(left, right):
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1

    for i in range(len(s)):
        len1 = expand_from_center(i, i)       # palindrome de longueur impaire
        len2 = expand_from_center(i, i + 1)   # palindrome de longueur paire
        length = max(len1, len2)
        if length > end - start:
            start = i - (length - 1) // 2
            end = i + length // 2

    return s[start:end+1]

# Exemples
print(longest_palindrome("babad"))  # Sortie : "bab" ou "aba"
print(longest_palindrome("cbbd"))   # Sortie : "bb"
