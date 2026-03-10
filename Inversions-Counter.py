# --- Versi Naive (Lambat tapi logikanya gampang) ---
def countInversionsNaive(arr):
    count = 0
    n = len(arr)
    # Cek setiap pasangan kombinasi i dan j
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] > arr[j]: # Jika yang di kiri lebih besar dari yang di kanan
                count += 1
    return count


# --- Versi Smart (Cepat pakai konsep Merge Sort) ---
def countInversionsSmart(arr):
    # Fungsi pembantu untuk membelah dan menggabungkan array
    def merge_and_count(left, right):
        merged = []
        count = 0
        i, j = 0, 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                merged.append(left[i])
                i += 1
            else:
                # INI DIA MAGISNYA! 
                # Jika angka di kanan lebih kecil, maka ia otomatis membentuk 
                # inversion dengan SEMUA sisa angka di list kiri.
                merged.append(right[j])
                count += len(left) - i 
                j += 1
                
        # Masukkan sisa angka jika salah satu list sudah habis
        merged.extend(left[i:])
        merged.extend(right[j:])
        return merged, count

    # Fungsi utama yang membelah array (Divide and Conquer)
    def sort_and_count(array):
        if len(array) <= 1:
            return array, 0
            
        mid = len(array) // 2
        left, inv_left = sort_and_count(array[:mid])
        right, inv_right = sort_and_count(array[mid:])
        
        merged, inv_merge = merge_and_count(left, right)
        
        # Total inversion adalah gabungan dari inversion di kiri, di kanan, dan saat digabung
        return merged, inv_left + inv_right + inv_merge

    # Kita hanya butuh jumlah inversion-nya (posisi ke-1), bukan array hasil urutnya
    _, total_inversions = sort_and_count(arr)
    return total_inversions


"""
    UJI COBA/CONTOH PENGGUNAAN
"""
array_uji = [8, 4, 2, 1] 
# (Pasangan inversion: 8-4, 8-2, 8-1, 4-2, 4-1, 2-1 = Total 6)

print("Jumlah Inversion (Naive):", countInversionsNaive(array_uji))
print("Jumlah Inversion (Smart):", countInversionsSmart(array_uji))