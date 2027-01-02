class Solution:
    def isPalindrome(self, s: str) -> bool:
        r = ''
        for i in s:
            if(i.isalnum()):  #isalnum() to check alphanumeric
                r+=i
        r = r.lower()   #all in same case
        if(r == r[::-1]):  #r == reverse of r
            return True
        else:
            return False