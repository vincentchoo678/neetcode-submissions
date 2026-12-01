class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        groups = {}

        for word in strs:
            label = "".join(sorted(word)) # sort alphabetically, then join them in label

            if label in groups:
                groups[label].append(word) # if the label group already existed, add the word to the group
            else:
                groups[label] = [word] # else, just put it in

        return list(groups.values())  # returns a list of each labels values    