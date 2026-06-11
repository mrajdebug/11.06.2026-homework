import os
os.system ("cls")

class Employee:
    def __init__(self, i: str, f: str, i_s: str, l: str, m: int, b: int):
        self.ism = i
        self.familiya = f
        self.ishga_joylashgan_sana = i_s
        self.lavozim = l
        self.maosh = m
        self.bonus = b

    def set_bonus(self):
        if self.maosh <= 10000000:
            self.bonus = self.maosh * 0.25
            print(f"Bonus: {self.bonus}")                 
            print(f"Jami maosh: {self.maosh + self.bonus}") 
        else:
            print("Maosh 10000000 dan baland bo`lsa bonus berilmaydi...")


e = Employee(
    input("Ism >>> "),
    input("Familiya >>> "),
    input("Ishga joylashgan sana >>> "),
    input("Lavozim >>> "),
    int(input("Maosh >>> ")),
    int(input("Bonus >>> "))
)

print(f"\nIsm : {e.ism} | Familiya : {e.familiya} | Ishga joylashgan sana: {e.ishga_joylashgan_sana} | Lavozim: {e.lavozim} | Maosh: {e.maosh} | Bonus: {e.bonus}\n")

e.set_bonus()