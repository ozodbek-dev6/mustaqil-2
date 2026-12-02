#1000 dan kichik barcha sonlar ichidan **bo‘luvchilari soni aynan 9** bo‘lgan sonlarni toping.
#Kirish:** oraliq `1–999`
#Chiqish:** sonlar ro‘yxati

for i in range(1, 1000):
    sanoq = 0

    for j in range(1, i + 1):
        if i % j == 0:
            sanoq += 1

    if sanoq == 9:
        print(i, end=" ")