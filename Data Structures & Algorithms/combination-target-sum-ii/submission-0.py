# if total > target:
#     total -= candidates[idx]
#     subset.pop()
#     idx += 1
#     dfs(idx,total)
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        
        res = set()  # Use a set to store unique combinations
        n = len(candidates)

        def backtrack(start, path, total, used_indices):
            if total == target:
                res.add(
                    tuple(sorted(path))
                )  # Store as a sorted tuple to prevent duplicates
                return
            if total > target or start > len(candidates):
                return

            seen = set()  # Track elements at the current recursion depth
            for i in range(start, n):
                if (
                    i in used_indices or candidates[i] in seen
                ):  # Skip used elements or duplicates at this level
                    continue

                seen.add(candidates[i])
                backtrack(
                    i + 1, path + [candidates[i]], total + candidates[i], used_indices | {i}
                )

        backtrack(0, [], 0, set())

        return [list(comb) for comb in res]  # Convert back to list format