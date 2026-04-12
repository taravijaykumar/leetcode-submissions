class TrieNode:
    def __init__(self, content=""):
        self.content = content
        self.children = {}
        self.is_file = False

class FileSystem:

    def __init__(self):
        self.root = TrieNode()

    def _traverse(self, path):
        node = self.root
        parts = path.split("/")[1:]
        for p in parts:
            node = node.children[p]
        return node

    def ls(self, path: str) -> List[str]:
        node = self.root if path == "/" else self._traverse(path)

        # if it's a file → return its name
        if node.is_file:
            return [path.split("/")[-1]]

        return sorted(node.children.keys())

    def mkdir(self, path: str) -> None:
        node = self.root
        for p in path.split("/")[1:]:
            if p not in node.children:
                node.children[p] = TrieNode()
            node = node.children[p]

    def addContentToFile(self, filePath: str, content: str) -> None:
        node = self.root
        parts = filePath.split("/")[1:]

        for p in parts:
            if p not in node.children:
                node.children[p] = TrieNode()
            node = node.children[p]

        node.is_file = True
        node.content += content

    def readContentFromFile(self, filePath: str) -> str:
        node = self._traverse(filePath)
        return node.content

# Your FileSystem object will be instantiated and called as such:
# obj = FileSystem()
# param_1 = obj.ls(path)
# obj.mkdir(path)
# obj.addContentToFile(filePath,content)
# param_4 = obj.readContentFromFile(filePath)