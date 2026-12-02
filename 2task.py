#**Vazifa:** A soni berilgan. Dastur bu son **toq** va **3 xonali** ekanligini aniqlaydi.
#Kirish:** bitta butun son `A`
#Chiqish:** `True` yoki `False`

a = int(input("soni kiriting: "))
toq = a % 2 != 0
uch_xonali = 100 <= a <= 999
print(toq)
print(uch_xonali)