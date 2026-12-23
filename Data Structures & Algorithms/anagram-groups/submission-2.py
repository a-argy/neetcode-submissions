class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # # this approach has the logn factor for sorting
        # stash = {}
        
        # for i, string in enumerate(strs):
        #     hashval = ''.join(sorted(string))
        #     if hashval not in stash:
        #         stash[hashval] = [string]
        #     else:
        #         stash[hashval].append(string)
        # result = []
        # for key in stash:
        #     result.append(stash[key])
        # return result

        # optimal solution
        stash = defaultdict(list)
        for s in strs:
            charmap = [0] * 26
            for ch in s:
                charmap[ord(ch) - ord("a")] += 1
            stash[tuple(charmap)].append(s)

        output = []
        for group in stash:
            output.append(stash[group])
        return output

            
            





        