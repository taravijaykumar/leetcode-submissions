from collections import OrderedDict

class AuthenticationManager:

    def __init__(self, timeToLive: int):
        self.tokens = OrderedDict()
        self.ttl = timeToLive

    def _evict(self, currentTime: int):
        while self.tokens:
            tokenId, expiry = next(iter(self.tokens.items()))

            if expiry > currentTime:
                break

            self.tokens.popitem(last=False)

    def generate(self, tokenId: str, currentTime: int) -> None:
        self._evict(currentTime)
        self.tokens[tokenId] = currentTime + self.ttl

    def renew(self, tokenId: str, currentTime: int) -> None:
        self._evict(currentTime)

        if tokenId in self.tokens:
            self.tokens[tokenId] = currentTime + self.ttl
            self.tokens.move_to_end(tokenId)

    def countUnexpiredTokens(self, currentTime: int) -> int:
        self._evict(currentTime)
        return len(self.tokens)