class Solution(object):
    def minLights(self, lights):
        n = len(lights)
        d = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                d[max(0, i - v)] += 1
                d[min(n, i + v + 1)] -= 1

        for i in range(1, n):
            d[i] += d[i - 1]

        b = 0
        j = 0
        while j < n:
            if d[j] == 0:
                b += 1
                j += 3
            else:
                j += 1
        return b


        """
        :type lights: List[int]
        :rtype: int
        """
        