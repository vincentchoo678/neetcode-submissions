class Solution:
    def isAnagram(self, s, t):

        if len(s) != len(t):
            return False
        
        count_s = {} # a: 1 (line 16), if a is detected again, a: 1+1 (line 13)
        count_t = {} 

        # Loop through string s
        for char in s:
            if char in count_s:
                count_s[char] += 1

            else: 
                count_s[char] = 1
        
        # Loop through string t
        for char in t:
            if char in count_t:
                count_t[char] += 1

            else: 
                count_t[char] = 1


        return count_s == count_t