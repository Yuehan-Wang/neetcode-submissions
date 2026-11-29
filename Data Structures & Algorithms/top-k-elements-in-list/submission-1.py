class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        for n in nums:
            freq[n] += 1
        count = [[] for _ in range(len(nums) + 1)]
        for ke, v in freq.items():
            count[v].append(ke)
        res = []
        for i in range(len(count) - 1, 0, -1):
            if len(res) == k:
                return res
            res.extend(count[i])
        return res

        

        