#Agar ikki sonning **bo‘luvchilari yig‘indisi** bir-biriga teng bo‘lsa, ular **do‘stona sonlar** deyiladi. 50 000 dan kichik barcha do‘stona son juftlarini toping.
#Kirish:** sonlar oraliq (1–50 000)
#Chiqish:** do‘stona juftliklar ro‘yxati

for i in range(1, 50000):
    a = 0

    for j in range(1, i):
        if i % j == 0:
            a += j

    b = 0

    for j in range(1, a):
        if a % j == 0:
            b += j

    if b == i and i < a and a < 50000:
        print(i, a)
