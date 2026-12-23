class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # ok we can keep track of the kth smallest occurance
        # we can also do a second pass over the dict to find the top-k still o(n)
        # i dont remember the top k algs
        # ok we can do one pass to get a dict with counts. Then we go over the dict, , and update the min as we go, evicting that min from the k


        # spent a while, heres first pass. did have to use hint three about bucket approach
        store = defaultdict(int)
        for i, num in enumerate(nums):
            store[num] += 1
        

        buckets = [[] for _ in range(len(nums))]
        for key in store:
            buckets[store[key]- 1].append(key)
        
        result = []
        for items in reversed(buckets):
            for item in items:
                result.append(item)
                k -= 1
                if k < 1:
                    return result
        
        return result










        