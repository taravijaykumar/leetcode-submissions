from collections import defaultdict

class TrieNode:
    def __init__(self):
        self.children = {}
        self.top3 = []  # store top 3 sentences


class AutocompleteSystem:
    def __init__(self, sentences, times):
        self.root = TrieNode()
        self.count = defaultdict(int)
        self.curr = ""
        
        for s, t in zip(sentences, times):
            self.count[s] = t
            self._add(s)

    def _add(self, sentence):
        node = self.root
        for ch in sentence:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
            
            # update top 3
            if sentence not in node.top3:
                node.top3.append(sentence)
            
            node.top3.sort(key=lambda x: (-self.count[x], x))
            if len(node.top3) > 3:
                node.top3.pop()

    def input(self, c):
        if c == '#':
            self.count[self.curr] += 1
            self._add(self.curr)
            self.curr = ""
            return []
        
        self.curr += c
        node = self.root
        
        for ch in self.curr:
            if ch not in node.children:
                return []
            node = node.children[ch]
        
        return node.top3