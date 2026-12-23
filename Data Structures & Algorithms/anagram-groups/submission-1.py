class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        stash = {}
        
        for i, string in enumerate(strs):
            hashval = ''.join(sorted(string))
            if hashval not in stash:
                stash[hashval] = [string]
            else:
                stash[hashval].append(string)
        result = []
        for key in stash:
            result.append(stash[key])
        return result


        