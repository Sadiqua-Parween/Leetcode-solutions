class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        ls = {}
        lt = {}
        for i in s:
            if i not in ls:
                ls[i] = 1
            else:
                ls[i] +=1
        
        for i in t:
            if i not in lt:
                lt[i] = 1
            else:
                lt[i] +=1
        
        if ls == lt:
            return True
        else:
            return False