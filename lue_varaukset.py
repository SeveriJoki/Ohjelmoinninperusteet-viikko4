"""
Ohjelma joka tulostaa tiedostosta luettujen varausten alkiot ja niiden tietotyypit

varausId | nimi | sähköposti | puhelin | varauksenPvm | varauksenKlo | varauksenKesto | hinta | varausVahvistettu | varattuTila | varausLuotu
------------------------------------------------------------------------
201 | Muumi Muumilaakso | muumi@valkoinenlaakso.org | 0509876543 | 2025-11-12 | 09:00:00 | 2 | 18.50 | True | Metsätila 1 | 2025-08-12 14:33:20
int | str | str | str | date | time | int | float | bool | str | datetime
------------------------------------------------------------------------
202 | Niiskuneiti Muumilaakso | niisku@muumiglam.fi | 0451122334 | 2025-12-01 | 11:30:00 | 1 | 12.00 | False | Kukkahuone | 2025-09-03 09:12:48
int | str | str | str | date | time | int | float | bool | str | datetime
------------------------------------------------------------------------
203 | Pikku Myy Myrsky | myy@pikkuraivo.net | 0415566778 | 2025-10-22 | 15:45:00 | 3 | 27.90 | True | Punainen Huone | 2025-07-29 18:05:11
int | str | str | str | date | time | int | float | bool | str | datetime
------------------------------------------------------------------------
204 | Nipsu Rahapulainen | nipsu@rahahuolet.me | 0442233445 | 2025-09-18 | 13:00:00 | 4 | 39.95 | False | Varastotila N | 2025-08-01 10:59:02
int | str | str | str | date | time | int | float | bool | str | datetime
------------------------------------------------------------------------
205 | Hemuli Kasvikerääjä | hemuli@kasvikeraily.club | 0463344556 | 2025-11-05 | 08:15:00 | 2 | 19.95 | True | Kasvitutkimuslabra | 2025-10-09 16:41:55
int | str | str | str | date | time | int | float | bool | str | datetime
------------------------------------------------------------------------
"""
from datetime import datetime

def muunna_varaustiedot(varaus: list) -> list:
    varaus_id = int(varaus[0])
    varauksen_pvm = datetime.strptime(varaus[4], "%Y-%m-%d").date()
    varauksen_klo = datetime.strptime(varaus[5], "%H:%M").time()
    varaus_vahvistettu = (varaus[8] == "True")
    varaus_luotu = datetime.strptime(varaus[10], "%Y-%m-%d %H:%M:%S")


    muutettu_varaus = []
    muutettu_varaus.append(varaus_id) 
    muutettu_varaus.append(str(varaus[1]))
    muutettu_varaus.append(str(varaus[2]))
    muutettu_varaus.append(str(varaus[3]))
    muutettu_varaus.append(varauksen_pvm)
    muutettu_varaus.append(varauksen_klo)
    muutettu_varaus.append(int(varaus[6]))
    muutettu_varaus.append(float(varaus[7]))
    muutettu_varaus.append(varaus_vahvistettu)
    muutettu_varaus.append(str(varaus[9]))
    muutettu_varaus.append(varaus_luotu)
    return muutettu_varaus

def hae_varaukset(varaustiedosto: str) -> list:
    varaukset = []
    varaukset.append(["varausId", "nimi", "sähköposti", "puhelin", "varauksenPvm", "varauksenKlo", "varauksenKesto", "hinta", "varausVahvistettu", "varattuTila", "varausLuotu"])
    with open(varaustiedosto, "r", encoding="utf-8") as f:
        for varaus in f:
            varaus = varaus.strip()
            varaustiedot = varaus.split('|')
            varaukset.append(muunna_varaustiedot(varaustiedot))
    return varaukset

def tulosta_tiedot_varauksista(varaukset: list) -> list:
    #suodatetaan listasta tarvittavat tiedot tulostamista varten
    vahvistetut_varaukset = []
    pitkät_varaukset = []
    varausten_vahvistusstatus = []
    vahvistettujen_kpl = 0
    ei_vahvistettuja_kpl = 0
    summa = 0

    for varaus in varaukset[1:]:
        if varaus[8] == True:
            vahvistetut_varaukset.append(varaus)
            vahvistettujen_kpl += 1
            varausten_vahvistusstatus.append("Vahvistettu")
        else:
            ei_vahvistettuja_kpl += 1
            varausten_vahvistusstatus.append("Ei vahvistettu")
        if varaus[6] >= 3:
            pitkät_varaukset.append(varaus)
        summa += varaus[7]
    summa_str = f"{summa:.2f}".replace(".", ",")

    #tulostus
    print("1) Vahvistetut varaukset")
    for varaus in vahvistetut_varaukset:
        print(f"- {varaus[1]}, {varaus[9]}, {varaus[10]}")
    print()

    print("2) Pitkät varaukset")
    for varaus in pitkät_varaukset:
        print(f"- {varaus[1]}, {varaus[10]}, kesto {varaus[6]} tuntia, {varaus[9]}")
    print()

    print("3) Varausten vahvistusstatus")
    for i, varaus in enumerate(varaukset[1:]):
        print (f"{varaus[1]} -> {varausten_vahvistusstatus[i]}")
    print()

    print("4) Yhteenveto vahvistuksista")
    print(f"- Vahvistettuja varauksia: {vahvistettujen_kpl} kpl")
    print(f"- Ei-vahvistettuja varauksia: {ei_vahvistettuja_kpl} kpl")
    print()

    print("5) Vahvistettujen varausten kokonaistulot")
    print(f"Vahvistettujen varausten kokonaistulot: {summa_str}€")
    print()
    return
    
def main():
    varaukset = hae_varaukset("varaukset.txt")
    print(" | ".join(varaukset[0]))
    print("------------------------------------------------------------------------")
    for varaus in varaukset[1:]:
        print(" | ".join(str(x) for x in varaus))
        tietotyypit = [type(x).__name__ for x in varaus]
        print(" | ".join(tietotyypit))
        print("------------------------------------------------------------------------")

    tulosta_tiedot_varauksista(varaukset)

if __name__ == "__main__":
    main()