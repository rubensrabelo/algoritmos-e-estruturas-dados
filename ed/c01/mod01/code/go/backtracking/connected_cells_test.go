package backtracking

import "testing"

func TestMaxConnectedRegion(t *testing.T) {
	tests := []struct {
		name     string
		grid     [][]int
		expected int
	}{
		{
			name: "exemplo do livro",
			grid: [][]int{
				{1, 1, 0, 0, 0},
				{0, 1, 1, 0, 0},
				{0, 0, 1, 0, 1},
				{1, 0, 0, 0, 1},
				{0, 1, 0, 1, 1},
			},
			expected: 5,
		},
		{
			name:     "matriz vazia",
			grid:     [][]int{},
			expected: 0,
		},
		{
			name: "apenas zeros",
			grid: [][]int{
				{0, 0},
				{0, 0},
			},
			expected: 0,
		},
		{
			name: "tudo conectado na diagonal",
			grid: [][]int{
				{1, 0, 0},
				{0, 1, 0},
				{0, 0, 1},
			},
			expected: 3,
		},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := MaxConnectedRegion(tt.grid); got != tt.expected {
				t.Errorf("MaxConnectedRegion() = %d; esperado %d", got, tt.expected)
			}
		})
	}
}
