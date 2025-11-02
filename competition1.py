def qiymat_uzunlik():
    list = [1,1,2,3,3,3,5,5,5,5,2,2,2,2,2,9]
    list2 = []
    before = list[0]
    count = 0
    for i in list:
       if i == before:
           count += 1
       else:
           list2.append((before, count))
           before = i
           count = 1
    list2.append((before, count))
    return list2
print(qiymat_uzunlik())
qiymat_uzunlik()
def uzunlik_3dankatta():
    result2 =  qiymat_uzunlik()
    list3 = []
    for qiymat, uzunlik in result2:
        if uzunlik >= 3:
            list3.append((qiymat, uzunlik))
    print(list3)

uzunlik_3dankatta()
def teskari_uzunlik():
        result2 = qiymat_uzunlik()
        list3 = []
        for qiymat, uzunlik in result2:
            if uzunlik >= 3:
                list3.append((qiymat, uzunlik))
        teskarisi = sorted(list3, key=lambda x: x[1], reverse=True)
        print(teskarisi)
teskari_uzunlik()



