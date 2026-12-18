class Solution:
    def findChampion(self, grid: List[List[int]]) -> int:
        c = 0
        for i in range(len(grid)):
            if sum(grid[i]) == len(grid[0])-1:
                return i
