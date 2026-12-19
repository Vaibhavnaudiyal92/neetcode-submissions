class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        res = defaultdict(list)


        for a in strs:

            c_array = [0]*26

            for c in a:

                c_array[ord(c)-ord('a')]+=1
            
            res[tuple(c_array)].append(a)
        
        
        return list(res.values())