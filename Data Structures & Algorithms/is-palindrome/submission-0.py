import re

class Solution:
    def isPalindrome(self, s: str) -> bool:

        ctext = re.sub(r'[^a-zA-Z0-9]', '', s.lower())

        return ctext == ctext[::-1]