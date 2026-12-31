class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # what does it mean for the answer to be unique?

        # brute force approach
        # we can use a hashmap to count the frequency of each value in the list
        # freq = dict(Counter(nums))
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        keys = sorted(freq, key=freq.get)
        
        return keys[-k:]
        
        
        