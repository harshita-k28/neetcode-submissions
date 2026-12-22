class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {} #hashmap
        freq = [[] for i in range(len(nums)+1)] #array containing lists where lists have the frequent elements according to there count (key=i)
        
        for n in nums: #counting the frequency of each number
            count[n] = 1 + count.get(n, 0)
        for n,c in count.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq) - 1, 0, -1): #we have to run i fromback to front in freq to get top k frequent elements
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res
