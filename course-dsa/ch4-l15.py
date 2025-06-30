def quick_sort_new(arr):
    """
    Sorts an array using the Quick Sort algorithm.
    """
    if len(arr) <= 1:
        return arr  # Base case: an array with 0 or 1 element is already sorted

    pivot = arr[len(arr) // 2]  # Choose the middle element as the pivot
    # Alternatively, you could choose:
    # pivot = arr[0]  # First element
    # pivot = arr[-1] # Last element
    # import random
    # pivot = random.choice(arr) # Random element

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort_new(left) + middle + quick_sort_new(right)

def quick_sort(nums, low, high):
    if low < high:
        middle = partition(nums, low, high)
        quick_sort(nums, low, middle - 1)
        quick_sort(nums, middle +1 , high)


def partition(nums, low, high):
    pivot = nums[high]
    i = low -1
    for j in range(low,high + 1):
        if nums[j] < pivot or j == high:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]
    return i


def main():
    input = [9, 6, 2, 1, 8, 7]
    quick_sort(input, 0, len(input)-1)
    print(input)
    print(quick_sort_new(input))


main()
