class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class WordDictionary:

    def __init__(self):
        self.children = {}

    def addWord(self, word: str) -> None:
        node = self
        for char in word:
            if char not in node.children.keys():
                node.children[char] = TrieNode()
            node = node.children[char]
        node.isEnd = True
        

    def search(self, word: str) -> bool:
        def dfs(j, root):
            curr = root
            for i in range(j, len(word)):
                if word[i] == '.':
                    for child in curr.children.values():
                        if dfs(i+1, child):
                            return True
                    return False
                else:
                    if word[i] not in curr.children.keys():
                        return False
                    curr = curr.children[word[i]]
            return curr.isEnd
            
        return dfs(0, self)
    


"""
ca

['.': {} 'b': {'.': {}, }]
"""