class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        seen = {} # keeps track, {num, count}

        #iterate through the nums array
        for num in nums:
            if num in seen:
                #if the number is in the map, increase the count
                seen[num] += 1 
            else:
                #else, we'll just add it as new.
                seen[num] = 1

        #create a bucket to store the frequency
        buckets = []
        for i in range(len(nums) + 1):
            buckets.append([])

        #store each num inside the bucket, using frequency as the index position
        for num, count in seen.items():
            buckets[count].append(num)

        #iterates through the bucket of frequency, right to left (most frequent to least frequent)
        result = []
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                result.append(num)
            if len(result) == k:
                return result
