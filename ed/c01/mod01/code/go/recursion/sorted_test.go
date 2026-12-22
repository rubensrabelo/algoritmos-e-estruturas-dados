package recursion

import "testing"

func TestIsSorted(t *testing.T) {
	tests := []struct {
		name     string
		input    []int
		expected bool
	}{
		{"vazio", []int{}, true},
		{"um elemento", []int{42}, true},
		{"ordenado", []int{1, 2, 4, 7, 10}, true},
		{"com duplicados", []int{1, 2, 2, 5}, true},
		{"desordenado", []int{1, 5, 3, 8, 9}, false},
		{"decrescente", []int{5, 4, 3, 2, 1}, false},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if got := IsSorted(tt.input); got != tt.expected {
				t.Errorf("IsSorted(%v) = %v; esperado %v", tt.input, got, tt.expected)
			}
		})
	}
}
