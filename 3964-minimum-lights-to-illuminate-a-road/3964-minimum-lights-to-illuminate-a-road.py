
class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        # Step 1: Existing bulbs using difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        # Step 2: Build visibility array
        visible = [False] * n
        coverage = 0

        for i in range(n):
            coverage += diff[i]
            visible[i] = coverage > 0

        # Step 3: Greedy placement
        count = 0
        i = 0

        while i < n:
            if visible[i]:
                i += 1
            else:
                count += 1

                # Place bulb at i + 1
                # It covers i, i+1, i+2
                i += 3

        return count
