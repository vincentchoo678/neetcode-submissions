class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    
        # Bucket the nums
        # Hash Map {num: frequency}

        seen = {}

        for num in nums:
            if num in seen:
                seen[num] += 1
            else:
                seen[num] = 1

        buckets = []
        for i in range(len(nums) + 1):
            buckets.append([])

        # for each i and count {num: frequency}
        for num, count in seen.items():
            buckets[count].append(num)

        # iterate backwards
        res = [] 
        for i in range(len(buckets) - 1, 0, -1):
            for num in buckets[i]:
                res.append(num)
                if len(res) == k:
                    return res