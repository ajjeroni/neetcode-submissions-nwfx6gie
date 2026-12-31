import heapq

class maxHeapNode:
    def __init__(self, val, freq):
        self.val = val
        self.freq = freq
    
    def __lt__(self, other):
        return self.freq < other.freq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # heap solution
        # nlogk

        freqs = {}
        for num in nums:
            freqs[num] = freqs.get(num, 0) + 1
       
        heap = []
        for num,freq in freqs.items():
            element = maxHeapNode(num, freq)
            
            heapq.heappush(heap, element)
            if len(heap) > k:
                heapq.heappop(heap)

        
        res = []
        while len(res) != k:
            res.append(heapq.heappop(heap).val)

        return res
