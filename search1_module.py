def binary_search(lst, value):
    """
    Ham tim kiem nhi phan.
    Tra ve True neu tim thay,
    nguoc lai tra ve False.
    """
    left = 0
    right = len(lst) - 1

    while left <= right:
        mid = (left + right) // 2

        if lst[mid] == value:
            return True
        elif lst[mid] < value:
            left = mid + 1
        else:
            right = mid - 1

    return False
