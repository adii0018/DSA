
class Solution:
    def possiblyEquals(self, s1, s2):
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            state = (i, j, diff)

            if state in memo:
                return memo[state]

            if i == n and j == m:
                return diff == 0

            ans = False

            # Parse numbers in s1
            num = 0
            for k in range(i, min(i + 3, n)):
                if not s1[k].isdigit():
                    break
                num = num * 10 + int(s1[k])
                if dfs(k + 1, j, diff + num):
                    ans = True
                    break

            if ans:
                memo[state] = True
                return True

            # Parse numbers in s2
            num = 0
            for k in range(j, min(j + 3, m)):
                if not s2[k].isdigit():
                    break
                num = num * 10 + int(s2[k])
                if dfs(i, k + 1, diff - num):
                    ans = True
                    break

            if ans:
                memo[state] = True
                return True

            # Match remaining characters
            if diff > 0 and j < m and not s2[j].isdigit():
                ans = dfs(i, j + 1, diff - 1)

            elif diff < 0 and i < n and not s1[i].isdigit():
                ans = dfs(i + 1, j, diff + 1)

            elif diff == 0 and i < n and j < m:
                if not s1[i].isdigit() and not s2[j].isdigit():
                    if s1[i] == s2[j]:
                        ans = dfs(i + 1, j + 1, 0)

            memo[state] = ans
            return ans

        return dfs(0, 0, 0)
