class TrieNode:
    def __init__(self):
        self.children = {}
        self.idx = float('inf')
        self.min_len = float('inf')
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word: str, idx: int) -> None:
        node = self.root

        if len(word) < node.min_len:
            node.min_len = len(word)
            node.idx = idx

        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]

            if len(word) < node.min_len:
                node.min_len = len(word)
                node.idx = idx

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if c not in node.children:
                break
            node = node.children[c]
        return node.idx

class Solution:
    def stringIndices(self, wordsContainer: List[str], wordsQuery: List[str]) -> List[int]:
        trie = Trie()

        for i, word in enumerate(wordsContainer):
            word = word[::-1]
            trie.insert(word, i)
        
        res = []
        for query in wordsQuery:
            query = query[::-1]
            res.append(trie.search(query))
        
        return res