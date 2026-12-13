class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        subset,curset=[],[]
        def BT(i):
            if i>=len(nums):
                subset.append(curset.copy())
                return 
            curset.append(nums[i])
            BT(i+1)
            curset.pop()
            BT(i+1)
        BT(0)
        return subset
