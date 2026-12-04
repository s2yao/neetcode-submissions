class TrieNode:
    def __init__(self, char=""):
        self.children = {}
        self.prev = None
        self.char = char
        self.end = False


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        root = TrieNode() 

        def walk_back(curr_ptr):
            ret = []
            trie_ptr = curr_ptr
            while trie_ptr.prev:
                curr_char = trie_ptr.char
                ret.append(curr_char)
                trie_ptr = trie_ptr.prev
            ret.reverse()
            return "".join(ret)

        for string in strs:
            curr_ptr = root

            for char in string:
                if char not in curr_ptr.children:
                    curr_ptr.children[char] = TrieNode(char)
                    curr_ptr.children[char].prev = curr_ptr

                curr_ptr = curr_ptr.children[char]

            curr_ptr.end = True

        curr_ptr = root

        while len(curr_ptr.children) == 1 and not curr_ptr.end:
            curr_ptr = next(iter(curr_ptr.children.values()))

        return walk_back(curr_ptr)