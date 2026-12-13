class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_text = ''.join([char for char in s if char.isalnum()])
        #clean_text = re.sub(r'[^a-zA-Z0-9]', '', s)
        s_lowered = clean_text.lower()
        l, r = 0, len(s_lowered) - 1      # moved down, uses the cleaned length

        while l < r:
            if s_lowered[l] != s_lowered[r]:
                return False
            l += 1
            r -= 1
        return True