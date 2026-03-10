def bubbleSortAnalisis(theSeq):
    n = len(theSeq)
    total_comparisons = 0
    total_swaps = 0
    passes_used = 0
    
    for i in range(n - 1):
        swapped = False # Penanda apakah ada pertukaran
        passes_used += 1
        
        # n - 1 - i digunakan karena ujung kanan pasti sudah terurut setelah tiap pass
        for j in range(n - 1 - i):
            total_comparisons += 1
            if theSeq[j] > theSeq[j + 1]:
                # Tukar posisinya
                theSeq[j], theSeq[j + 1] = theSeq[j + 1], theSeq[j]
                total_swaps += 1
                swapped = True
                
        print(f"State setelah pass {passes_used}: {theSeq}")
        
        # Fitur early termination: Jika tidak ada yang ditukar, berarti sudah terurut!
        if not swapped:
            break
            
    return (theSeq, total_comparisons, total_swaps, passes_used)

"""
    UJI COBA/CONTOH PENGGUNAAN
"""
print("\nMengurutkan [5, 1, 4, 2, 8]:")
print("Hasil akhir:", bubbleSortAnalisis([5, 1, 4, 2, 8]))

print("\nMengurutkan [1, 2, 3, 4, 5]:")
print("Hasil akhir:", bubbleSortAnalisis([1, 2, 3, 4, 5]))