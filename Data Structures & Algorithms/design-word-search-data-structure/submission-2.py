class Node:
    def __init__(self):
        self.childern={}
        self.end=False

class WordDictionary:

    def __init__(self):
        self.root=Node()

    def addWord(self, word: str) -> None:
        curr=self.root
        for c in word:
            if c not in curr.childern:
                curr.childern[c]=Node()
            curr=curr.childern[c]
        curr.end=True

    
    def search(self, word: str) -> bool:
        curr=self.root
        x=len(word)
        def dfs(curr,i):
            if x == i :
                return curr.end
            elif word[i]==".":
                for ch in curr.childern.values():
                    if dfs(ch,i+1):
                        return True
                return False
            elif word[i] not in curr.childern:
                return False
            else:
                return dfs(curr.childern[word[i]],i+1)



        return dfs(curr,0)

        
