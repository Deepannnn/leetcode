class Solution(object):
    def isPalindrome(self, s):
        string="".join(ch.lower() for ch in s if ch.isalnum())
        return string==string[::-1]