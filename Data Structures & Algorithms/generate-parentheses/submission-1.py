class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans=[]
        def bt(n,c,path):
            if c<0:
                return
            if n==0:
                if c==0:
                    ans.append(path)
                return 
            bt(n-1,c+1,path+"(")
            bt(n-1,c-1,path+")")


        bt(n*2,0,"")
        return ans
        