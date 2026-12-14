#import Minu_Oma_module1
from Minu_Oma_module1 import *


# tervita() fumktsiooni kasutamine
tervita("Kasutaja")
nimi1=input("Sisesta oma nimi: ")
tervita(nimi1)

#summa() funktsiooni kasutamine
a = int(input("Sisesta esimene arv: "))
b = int(input("Sisesta teine arv: "))
tulemus=summa(a, b)
print(f"Kahe arvu summa on: {tulemus}")

tulemus=summa(5, 10)
print(f"Kahe arvu summa on: {tulemus}")

# summa_ja_korrutis() funktsiooni kasutamine
a = float(input("Sisesta esimene arv: "))
b = float(input("Sisesta teine arv: "))
tulemus_s, tulemus_k = summa_ja_korrutis(a, b)
print(f"Kahe arvu summa on: {tulemus_s}")
print(f"Kahe arvu korrutis on: {tulemus_k}")

opilased = [("Mari", 17), ("Juku", 15), ("Anu", 16)]
print(sorted(opilased, key=lambda o: o[1]))     # vanuse järgi
print(max(opilased, key=lambda o: o[1]))        # vanim


