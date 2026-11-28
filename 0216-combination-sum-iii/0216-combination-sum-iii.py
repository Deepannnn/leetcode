class Solution(object):
    def combinationSum3(self, k, n):
        results = []

        def backtrack(start, remaining, path):
            if len(path) == k:
                if remaining == 0:
                    results.append(list(path))
                return

            for i in range(start, 10):
                if i > remaining:
                    break

                path.append(i)
                backtrack(i + 1, remaining - i, path)
                path.pop()

        backtrack(1, n, [])
        return results
