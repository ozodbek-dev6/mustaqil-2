#**Vazifa:** A va B sonlari berilgan. Dastur ikkala son ham **toq** ekanligini aniqlaydi.
#Kirish:** ikki butun son `A B`
#Chiqish:** `True` agar ikkisi ham toq bo‘lsa, aks holda `False`

A = int(input("birinchi soni kiriting: "))
B = int(input("ikkinchi soni kiriting: "))

if A % 2 != 0 and B % 2 != 0:
    print(True)
else:
    print(False)