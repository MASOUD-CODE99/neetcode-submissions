class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ans=False
        visited = set()
        def bt(i,j,word_indix):
            nonlocal ans
            if (not(0<=i<len(board)) or not(0<=j<len(board[0]))) or board[i][j] != word[word_indix] or (i,j) in visited:
                return
            if word_indix ==len(word)-1:
                ans=True
                return

            visited.add((i,j))

            bt(i+1,j,word_indix+1)
            bt(i-1,j,word_indix+1)
            bt(i,j+1,word_indix+1)
            bt(i,j-1,word_indix+1)

            visited.remove((i,j))



    
 
            
        for i in range(len(board)):
            for j in range(len(board[0])):
                if ans:
                    return True
                bt(i,j,0)
        
        return ans 
        