class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        anagrams={}
        # approach is that  simple first read all elmement one by one in form the  str lsit 
        for i in strs:
        #then sort teh strings and use it as key in the hashmap
            sorted_str= ''.join(sorted(i))
        #check if the key  present inthe angram haspmap or not if present then append the value to the key else create new key and value pair
            if sorted_str in anagrams:
                anagrams[sorted_str].append(i)
            else:
                anagrams[sorted_str] = [i]

        return list(anagrams.values())

        