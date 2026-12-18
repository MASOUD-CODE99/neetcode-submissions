class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res=[]
        path=[]
        candidates.sort()
        def bt(i,cur):
            ########################
            if cur==target:
                res.append(path[:])
                return 
            if cur>target or len(candidates)<=i:
                return
            ########################
            for x in range(i,len(candidates)):
                if  x>i and candidates[x]==candidates[x-1]:
                    continue
                path.append(candidates[x])
                bt(x+1,cur+candidates[x])
                path.pop()
            

        bt(0,0)
        return res

        