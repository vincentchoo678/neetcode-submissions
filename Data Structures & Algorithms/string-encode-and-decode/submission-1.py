class Solution:

    def encode(self, strs: List[str]) -> str:

        # [guns, airpods, bottle]
        # iterate through the strs

        # put them into 1 string
        # add the length of the str of each array
        # attach a "#" breaker after

        # '4#guns7#airpods6#bottle'
        # send it as a string to decpde

        res = ''

        for words in strs:
            res += str(len(words)) + "#" + words
        return res

    def decode(self, s: str) -> List[str]:
        
        # two counter, i and j.
        # i to be the position of the current and next strings length
        # j to be the breaker indicator as well as the slice of word

        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1

            # get the length (4#guns) - > (4)
            length = int(s[i:j])

            # 4#guns7#airpods6#bottle'
            word = s[j + 1: j + 1 + length]
            res.append(word)

            i = j + 1 + length

        return res



















