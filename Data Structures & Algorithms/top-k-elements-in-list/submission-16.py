class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1

        bucket = [[] for _ in range(max(counts.values()) + 1)]
        
        for num, count in counts.items():
            bucket[count].append(num)

        res = []

        for count in range(len(bucket) - 1, 0, -1):
            res.extend(bucket[count])
            if len(res) >= k:
                return res
        return res
