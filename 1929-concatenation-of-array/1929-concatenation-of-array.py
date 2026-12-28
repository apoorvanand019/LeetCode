class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        n=len(nums)
        arr=[]
        for i in range(2 * n):
            arr.append(nums[i % n] )
            

        return arr
        