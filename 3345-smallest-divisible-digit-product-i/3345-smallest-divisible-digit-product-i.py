class Solution(object):
    def smallestNumber(self, n, t):
        i=n
        while i>=n:
            p=1
            for j in str(i):
                p*=int(j)
            if p%t==0:
                return i
            i+=1
        """
        :type n: int
        :type t: int
        :rtype: int
        """
        