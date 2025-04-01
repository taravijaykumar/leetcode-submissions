class ValidWordAbbr:

    def __init__(self, dictionary: List[str]):
        self.dict = collections.defaultdict(set)
        for word in dictionary:
            self.dict[self._get_abbreviation(word)].add(word)

    def isUnique(self, word: str) -> bool:        
        abb_word = self._get_abbreviation(word)
        if abb_word not in self.dict: return True
        if word in self.dict[abb_word] and len(self.dict[abb_word]) == 1: return True
        return False

    def _get_abbreviation(self, word: str) -> str:
        if len(word) == 1 or len(word) == 2:
            return word
        return ''.join([word[0], str(len(word) - 2), word[-1]])