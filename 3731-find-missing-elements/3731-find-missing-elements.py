class Solution(object):
    def findMissingElements(self, nums):
        a=set()
        for i in range(min(nums),max(nums)+1):
            if i not in nums:
                a.add(i)
        return sorted(list(a))

        """
        :type nums: List[int]
        :rtype: List[int]
        """
        