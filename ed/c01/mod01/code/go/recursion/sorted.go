package recursion

import "cmp"

func IsSorted[T cmp.Ordered](arr []T) bool {
	n := len(arr)
	if n <= 1 {
		return true
	}

	if arr[0] > arr[1] {
		return false
	}

	return IsSorted(arr[1:])
}
