#**Vazifa:** 0 dan 99 gacha bo‘lgan sonlardan **raqamlari tarkibida `3`** raqami qatnashganlarini toping. Shuningdek, ularning umumiy sonini hisoblang.
#Kirish:** sonlar oraliq (0–99)
#Chiqish:** topilgan sonlar ro‘yxati va ularning soni

import os
os.system("cls")
for i in range(100):

    if str(i).find("3") != -1:
        print(i,end=" ")