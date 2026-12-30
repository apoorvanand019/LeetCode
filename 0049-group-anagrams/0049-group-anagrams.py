class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        result={}

        for x in strs:
            key = "".join(sorted(x))

            if key not in result:
                result[key]=[]

            result[key].append(x)
        return list(result.values())
        