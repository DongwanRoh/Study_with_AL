def max_search(arr):
    if not arr:
        return None
    max_val = arr[0]
    for num in range(1, len(arr)):
        if arr[num] > max_val:
            max_val = arr[num]
    return max_val

if __name__ == "__main__":
    arr = [3, 1, 4, 1, 5, 9]
    print(max_search(arr))
