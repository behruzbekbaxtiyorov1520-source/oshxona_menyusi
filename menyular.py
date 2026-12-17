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
