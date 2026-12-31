class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # what does it mean for the answer to be unique?

        # brute force approach

        # freq = {}
        # for num in nums:
        #     freq[num] = freq.get(num, 0) + 1

        # keys = sorted(freq, key=freq.get)
        
        # return keys[-k:]

        # optimization
        # bucket sort algorithm
        freqs = {}
        buckets = [[] for _ in range(len(nums) + 1)]
        
        for num in nums:
            freqs[num] = freqs.get(num, 0) + 1
        
        for num,freq in freqs.items():
            buckets[freq].append(num)

        res = []
        for i in range(len(buckets)-1,0,-1):
            for j in buckets[i]:
                res.append(j)

                if len(res) == k:
                    return res





        
        









        