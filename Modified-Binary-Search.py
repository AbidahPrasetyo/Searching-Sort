def find_left_boundary(arr, target):
    left, right = 0, len(arr) - 1
    result = -1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            result = mid
            right = mid - 1  # Ketemu, tapi kita geser terus ke kiri
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return result

def find_right_boundary(arr, target):
    left, right = 0, len(arr) - 1
    result = -1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            result = mid
            left = mid + 1  # Ketemu, tapi kita geser terus ke kanan
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return result

def countOccurrences(sortedList, target):
    left_index = find_left_boundary(sortedList, target)
    if left_index == -1:
        return 0 # Angka tidak ditemukan sama sekali
    
    right_index = find_right_boundary(sortedList, target)
    return (right_index - left_index) + 1

"""
    UJI COBA/CONTOH PENGGUNAAN
"""
print(countOccurrences([1, 2, 4, 4, 4, 4, 7, 9, 12], 4))