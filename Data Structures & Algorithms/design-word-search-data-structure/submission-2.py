class WordDictionary:

    def __init__(self):
        self.words = set()
        self.trie = {"":{}}

    def addWord(self, word: str) -> None:
        self.words.add(word)
        node = self.trie[""]
        for char in word:
            if char not in node:
                node[char] = {}
            node = node[char]


    def search(self, word: str) -> bool:
        def backtrack(idx: int, word: int, node: dict, bucket: str) -> bool:
            if idx >= len(word):
                if bucket in self.words:
                    return True
                return False

            if word[idx] != "." and word[idx] not in node:
                return False

            # print(idx, word[idx], word, node)
            res = False
            if word[idx] != ".":
                res = res or backtrack(idx+1,word,node[word[idx]], bucket+word[idx])
            else:
                for key, _ in node.items():
                    if key in node:
                        res = res or backtrack(idx+1,word,node[key],bucket+key)
            
            return res

        return backtrack(0,word, self.trie[""],"")
    

    