menyu = {
    "osh": 28000,
    "lag'mon": 26000,
    "manti": 25000,
}


def menyuni_korsat():
    for taom, narx in menyu.items():
        print(f"{taom}: {narx} so'm")

def taom_qosh(nomi, narx):
    menyu[nomi.lower()] = narx

def hisobla(buyurtmalar):
    jami = 0
    for taom in buyurtmalar:
        jami += menyu.get(taom.lower(), 0)
    return jami


def chegirmali_narx(summa, foiz):
    return int(summa * (1 - foiz / 100))
