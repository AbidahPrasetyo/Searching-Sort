def mergeThreeSortedLists(listA, listB, listC):
    result = []
    # Ini adalah 'pointer' atau penanda urutan untuk masing-masing list
    i, j, k = 0, 0, 0 
    lenA, lenB, lenC = len(listA), len(listB), len(listC)

    # Lakukan perulangan selama masih ada data di salah satu list
    while i < lenA or j < lenB or k < lenC:
        # Ambil nilainya. Jika list sudah habis terpakai, kita anggap nilainya tak terhingga (infinity)
        # Tujuannya supaya list yang sudah habis tidak akan terpilih lagi sebagai nilai terkecil
        valA = listA[i] if i < lenA else float('inf')
        valB = listB[j] if j < lenB else float('inf')
        valC = listC[k] if k < lenC else float('inf')

        # Cari nilai yang paling kecil di antara ketiga penunjuk saat ini
        min_val = min(valA, valB, valC)
        result.append(min_val)

        # Geser pointer ke kanan HANYA pada list yang nilai terkecilnya baru saja kita ambil
        if min_val == valA:
            i += 1
        elif min_val == valB:
            j += 1
        else:
            k += 1

    return result

"""
    UJI COBA/CONTOH PENGGUNAAN
"""
print("Hasil merge:", mergeThreeSortedLists([1, 5, 9], [2, 6, 10], [3, 4, 7]))