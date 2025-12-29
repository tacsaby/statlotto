import tkinter as tk
import random
from collections import Counter

def statisztikai_generalas():
    """
    10.000 sorsolást végez, és a leggyakoribb 5 számot írja ki.
    """
    osszes_szam = []
    
    # 10 000 alkalommal sorsolunk 5 számot
    for _ in range(10000):
        sorsolas = random.sample(range(1, 91), 5)
        osszes_szam.extend(sorsolas)
    
    # Megszámoljuk az előfordulásokat
    szamlalo = Counter(osszes_szam)
    
    # Kiválasztjuk az 5 leggyakoribbat
    # A most_common(5) listát ad vissza: [(szám, gyakoriság), ...] formában
    leggyakoribbak = szamlalo.most_common(5)
    
    # Csak a számokat tartjuk meg és sorba rendezzük őket
    vegeredmeny = sorted([szam for szam, gyakorisag in leggyakoribbak])
    
    # Megjelenítés
    eredmeny_szoveg = ", ".join(map(str, vegeredmeny))
    label_eredmeny.config(text=eredmeny_szoveg)
    label_info.config(text="10.000 szimuláció alapján a leggyakoribbak:")

# --- GUI Felépítése ---

root = tk.Tk()
root.title("Statisztikai Lottó Generátor")
root.geometry("400x250")

label_cim = tk.Label(root, text="Lottó Statisztika", font=("Arial", 14, "bold"))
label_cim.pack(pady=10)

label_info = tk.Label(root, text="Kattints a gombra a szimulációhoz!", font=("Arial", 10))
label_info.pack()

label_eredmeny = tk.Label(root, text="", font=("Arial", 18, "bold"), fg="darkgreen")
label_eredmeny.pack(pady=20)

gomb_futtat = tk.Button(root, text="10.000 sorsolás lefuttatása", 
                        command=statisztikai_generalas,
                        bg="lightgrey", padx=10, pady=5)
gomb_futtat.pack(pady=10)

root.mainloop()
