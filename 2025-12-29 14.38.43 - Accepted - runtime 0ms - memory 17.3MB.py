class Solution:
    def destCity(self, paths: List[List[str]]) -> str:
        sources = set(path[0] for path in paths)
        for path in paths:
            if path[1] not in sources:
                return path[1]