class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False
        d={}
        for i in range(len(s)):
            if s[i] in d:
                d[s[i]] += 1
            else:
                d[s[i]] = 1
        d1={}
        for i in range(len(t)):
            if t[i] in d1:
                d1[t[i]] += 1
            else:
                d1[t[i]] = 1
        
        if d == d1:
            return True
            
        return False
        
        