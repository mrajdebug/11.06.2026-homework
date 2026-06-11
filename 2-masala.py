import os
os.system ('cls')

class Restoran:
    def __init__(self,  i_v: int):
        self.ish_vaqti = i_v
        self.menyu = []

    def add_food(self, yangi_ovqat):
        self.menyu.append(yangi_ovqat)

    def get_work_time(self):
        return self.ish_vaqti

r = Restoran(
    int(input("Ishlash vaqti >>> ")),
)

nechta = int(input("Nechta ovqat kiritmoqchisiz? >>> "))
for i in range(nechta):
    ovqat = input(f"{i+1} - ovqatning nomini kiriting: ")
    r.add_food(ovqat)

print(f"\nIsh vaqti: {r.get_work_time()}")
print("----- Menyu -----")
for ovqat in r.menyu:
    print(f" - {ovqat}")

