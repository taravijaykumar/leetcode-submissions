class Solution:
    def suggestedProducts(self, products: List[str], searchWord: str) -> List[List[str]]:
        trie = Trie()
        products.sort()

        for word in products:
            trie.insert(word)
        
        res = []
        for i in range(len(searchWord)):
            prefix = searchWord[:i+1]
            res.append(trie.getWords(prefix))

        return res
        

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for c in word:
            if c not in node.children:
                node.children[c] = TrieNode()
            node = node.children[c]
        node.is_end = True

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if c not in node.children:
                return False
            node = node.children[c]
        return node.is_end

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            if c not in node.children:
                return False
            node = node.children[c]
        return True

    def getWords(self, prefix):
        node = self.root

        # Step 1: move to prefix node
        for c in prefix:
            if c not in node.children:
                return []
            node = node.children[c]

        res = []

        # Step 2: DFS from prefix node
        def dfs(n, path):
            if len(res) == 3:   # only 3 suggestions
                return

            if n.is_end:
                res.append(path)

            for c in n.children:
                dfs(n.children[c], path + c)

        dfs(node, prefix)
        return res