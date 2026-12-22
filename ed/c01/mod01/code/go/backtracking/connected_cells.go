package backtracking

func MaxConnectedRegion(grid [][]int) int {
	if len(grid) == 0 || len(grid[0]) == 0 {
		return 0
	}

	rows, cols := len(grid), len(grid[0])
	visited := make([][]bool, rows)
	for i := range visited {
		visited[i] = make([]bool, cols)
	}

	maxRegion := 0
	for r := 0; r < rows; r++ {
		for c := 0; c < cols; c++ {
			if grid[r][c] == 1 && !visited[r][c] {
				size := countRegionSize(grid, visited, r, c)
				if size > maxRegion {
					maxRegion = size
				}
			}
		}
	}

	return maxRegion
}

func countRegionSize(grid [][]int, visited [][]bool, r, c int) int {
	if r < 0 || r >= len(grid) || c < 0 || c >= len(grid[0]) {
		return 0
	}
	if visited[r][c] || grid[r][c] == 0 {
		return 0
	}

	visited[r][c] = true
	size := 1

	directions := [8][2]int{
		{-1, -1}, {-1, 0}, {-1, 1},
		{0, -1},           {0, 1},
		{1, -1},  {1, 0},  {1, 1},
	}

	for _, dir := range directions {
		size += countRegionSize(grid, visited, r+dir[0], c+dir[1])
	}

	return size
}
