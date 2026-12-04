class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs) == 1:
            return strs[0]
        ret = []
        strs.sort()
        str1 = strs[0]
        str2 = strs[-1]
        print(strs)

        for idx, str1_char in enumerate(str1):
            str2_char = str2[idx]
            if str2_char != str1_char:
                break
            ret.append(str2_char)
        
        return "".join(ret)