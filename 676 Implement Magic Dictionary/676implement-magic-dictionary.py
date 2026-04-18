class TrieNode:
    def __init__(self):
        self.children = {}
        self.isWord = False


class MagicDictionary:

    def __init__(self):
        self.trie = TrieNode()

    def buildDict(self, dictionary: List[str]) -> None:
        for word in dictionary:
            node = self.trie
            for c in word:
                if c not in node.children:
                    node.children[c] = TrieNode()
                node = node.children[c]
            node.isWord = True

    def search(self, searchWord: str) -> bool:
        def dfs(node, i, diff):
            if i == len(searchWord):
                return diff == 1 and node.isWord

            for ch in node.children:
                if ch == searchWord[i]:
                    if dfs(node.children[ch], i + 1, diff):
                        return True
                else:
                    if diff == 0 and dfs(node.children[ch], i + 1, 1):
                        return True

            return False

        return dfs(self.trie, 0, 0)