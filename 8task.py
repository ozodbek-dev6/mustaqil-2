#100 dan kichik sonlar ichidan raqamlari **bir-biriga teskari** va **ikkalasi ham tub** bo‘lgan juftliklarni toping.
#Kirish:** oraliq `10–99`
#Chiqish:** teskari juftliklar ro‘yxati
for i in range(10, 100):
    a = i // 10
    b = i % 10

    teskari = b * 10 + a

    sanoq1 = 0
    sanoq2 = 0

    for j in range(1, i + 1):
        if i % j == 0:
            sanoq1 += 1

    for j in range(1, teskari + 1):
        if teskari % j == 0:
            sanoq2 += 1

    if sanoq1 == 2 and sanoq2 == 2 and i < teskari:
        print(i, "-", teskari)