class TrieNode:
    def __init__(self):
        self.value = None
        self.children = {}

class FileSystem:

    def __init__(self):
        self.root = TrieNode()
        
    def createPath(self, path: str, value: int) -> bool:
        components = path.split("/")[1:]
        node = self.root

        for i, folder in enumerate(components):
            if folder not in node.children:
                if i != len(components) - 1:
                    return False
                node.children[folder] = TrieNode()
            
            node = node.children[folder]

        if node.value is not None:
            return False

        node.value = value
        return True


    def get(self, path: str) -> int:
        components = path.split("/")[1:]
        node = self.root

        for folder in components:
            if folder not in node.children:
                return -1
            node = node.children[folder]

        return node.value if node.value is not None else -1