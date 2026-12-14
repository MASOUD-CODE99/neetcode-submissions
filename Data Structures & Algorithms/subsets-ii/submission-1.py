class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        cur,subset=[],[]
        nums.sort()
        def BT(i):
            if i>=len(nums):
                subset.append(cur.copy())
                return
            cur.append(nums[i])
            BT(i+1)
            cur.pop()
            while i+1 <len(nums) and nums[i]==nums[i+1]:
                i+=1
            BT(i+1)
        BT(0)
        return subset
        