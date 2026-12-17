class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        comb=[]
        path=[]
        cur=0
        def bt(i,cur):
            if cur==target:
                comb.append(path[:])
                return
            if cur>target:
                return 

            for x in range(i,len(nums)):
                path.append(nums[x])
                bt(x,cur+nums[x])
                path.pop()
            
        bt(0,0)
        return comb
        