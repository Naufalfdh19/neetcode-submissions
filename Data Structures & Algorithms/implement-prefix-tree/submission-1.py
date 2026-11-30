class PrefixTree:

    def __init__(self):
        self.words = {}
        self.prefix = {"": {}}

    def insert(self, word: str) -> None:
        node = self.prefix[""]
        for w in word:
            # print(w, self.prefix)
            if w not in node:
                node[w] = {}
            node = node[w]

        self.words[word] = True

    def search(self, word: str) -> bool:
        if word in self.words:
            return True

        return False

    def startsWith(self, prefix: str) -> bool:
        node = self.prefix[""]
        for p in prefix:
            if p not in node:
                return False
            node = node[p]
        
        return True
        