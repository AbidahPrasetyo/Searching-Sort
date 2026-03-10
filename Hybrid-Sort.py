# Fungsi dasar Insertion Sort
def insertionSort(theSeq):
    for i in range(1, len(theSeq)):
        value = theSeq[i]
        pos = i
        while pos > 0 and value < theSeq[pos - 1]:
            theSeq[pos] = theSeq[pos - 1]
            pos -= 1
        theSeq[pos] = value
    return theSeq

# Fungsi dasar Selection Sort
def selectionSort(theSeq):
    n = len(theSeq)
    for i in range(n - 1):
        smallNdx = i
        for j in range(i + 1, n):
            if theSeq[j] < theSeq[smallNdx]:
                smallNdx = j
        if smallNdx != i:
            theSeq[i], theSeq[smallNdx] = theSeq[smallNdx], theSeq[i]
    return theSeq

# Inilah si fungsi Hybrid 
def hybridSort(theSeq, threshold=10):
    if len(theSeq) < threshold:
        print("Data sedikit, menggunakan Insertion Sort!")
        return insertionSort(theSeq)
    else:
        print("Data banyak, menggunakan Selection Sort!")
        return selectionSort(theSeq)

"""
    UJI COBA/CONTOH PENGGUNAAN
"""
print(hybridSort([9, 2, 5, 1, 4])) # Karena elemennya cuma 5 (di bawah 10), pakai Insertion
print(hybridSort([23, 1, 4, 15, 6, 8, 9, 10, 2, 11, 14, 20])) # Karena ada 12 elemen, pakai Selection