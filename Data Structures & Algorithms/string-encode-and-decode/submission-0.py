class Solution:

    def encode(self, strs: List[str]) -> str:

        # attach the length of the string, seperated with a #.
        # this length and the hash will be used in the decode section.
        # the array of string will be in one string.

        res = ''
        
        for word in strs:
            res += str(len(word)) + "#" + word

        return res

    def decode(self, s: str) -> List[str]:
        
        # iterate through the whole string
        # i and j
        # j is used to splice the actual word.
        # we will also store the actual length of the word
        # we append the j + 1 (after each #) up until the last letter of the word (j + 1 + length)
        # s[beginning of the word: ending of the word]
        # append from the begining to end to an array

        res = []
        i = 0

        while i < len(s):

            j = i

            while s[j] != "#":
                j += 1 

            length = int(s[i:j])

            res.append(s[j + 1: j + 1 + length])
            i = j + 1 + length
        return res



