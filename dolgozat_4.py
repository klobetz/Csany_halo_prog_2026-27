#1.feladat:

meret = float(input("A fájl mérete (MB): "))
sebesseg = float(input("A kapcsolat sebessége (Mbit/s): "))

if sebesseg <= 0 or meret <= 0:
    print("A sebesség vagy a méret csak pozitív szám lehet!")

else:
    masodperc = round(meret * 8 / sebesseg)
    perc = masodperc // 60
    mp = masodperc % 60
    print(f"A letöltés ideje: {perc} perc {mp} mp")
    if masodperc < 30:
        print("Értékelés: gyors")
    elif masodperc <= 120:
        print("Értékelés: közepes")
    else:
        print("Értékelés: lassú")


#2.feladat
felhasznalonev = "Admin2026"

while True:
    jelszo = input("Add meg az új jelszót: ")
    hiba = False

    if len(jelszo) < 8:
        print("Hiba: legalább 8 karakter szükséges!")
        hiba = True

    van_szam = False
    van_nagybetu = False
    for karakter in jelszo:
        if karakter.isdigit():
            van_szam = True
        if karakter.isupper():
            van_nagybetu = True

    if not van_szam:
        print("Hiba: legalább egy számjegy szükséges!")
        hiba = True
    if not van_nagybetu:
        print("Hiba: legalább egy nagybetű szükséges!")
        hiba = True
    if jelszo == felhasznalonev:
        print("Hiba: a jelszó nem egyezhet meg a felhasználónévvel!")
        hiba = True

    if not hiba:
        print("A jelszó elfogadva.")
        break

#3. feladat:
napok = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]
forgalom = [120, 85, 0, 240, 310, 95, 150]

for i in range(len(napok)):
    print(f"{napok[i]}: {forgalom[i]} GB")

osszeg = sum(forgalom)
atlag = osszeg / len(forgalom)
print(f"Összes forgalom: {osszeg} GB")
print(f"Átlagos napi forgalom: {(atlag):.2f} GB")

legnagyobb_nap = napok[forgalom.index(max(forgalom))]
legkisebb_nap = napok[forgalom.index(min(forgalom))]
print(f"Legnagyobb forgalmú nap: {legnagyobb_nap} ({max(forgalom)} GB)")
print(f"Legkisebb forgalmú nap: {legkisebb_nap} ({min(forgalom)} GB)")

db = 0
for f in forgalom:
    if f > atlag:
        db += 1
print(f"Átlag feletti napok száma: {db}")

nagy = []
for f in forgalom:
    if f > 100:
        nagy.append(f)
print("100 GB feletti napok forgalma:", *sorted(nagy, reverse=True))

keresett = int(input("Kérek egy forgalomértéket (GB): "))
darab = forgalom.count(keresett)
print(f"Ennyiszer szerepel: {darab}")
if darab > 0:
    hely = forgalom.index(keresett)
    print(f"Először a(z) {hely + 1}. napon ({napok[hely]}) volt.")
else:
    print("Ez az érték nem szerepel a listában.")


#4. feladat:
def uj_jegy(leirasok, prioritasok):
    leiras = input("A hiba leírása: ")
    if leiras == "":
        print("A leírás nem lehet üres, a jegy nem került rögzítésre.")
        return
    while True:
        szoveg = input("Prioritás (1 - alacsony, 2 - normál, 3 - kritikus): ")
        if not szoveg.isdigit():
            print("Hiba: számot adj meg!")
        elif int(szoveg) < 1 or int(szoveg) > 3:
            print("Hiba: a prioritás 1 és 3 közötti szám lehet!")
        else:
            break
    leirasok.append(leiras)
    prioritasok.append(int(szoveg))
    print("A jegy rögzítve.")


def jegyek_listazasa(leirasok, prioritasok):
    if len(leirasok) == 0:
        print("Nincs nyitott hibajegy.")
    else:
        for i in range(len(leirasok)):
            print(f"{i + 1}. {leirasok[i]} (prioritás: {prioritasok[i]})")


def legsurgosebb(leirasok, prioritasok):
    if len(leirasok) == 0:
        return ""
    return leirasok[prioritasok.index(max(prioritasok))]


def jegy_lezarasa(leirasok, prioritasok):
    szoveg = input("A lezárandó jegy sorszáma: ")
    if not szoveg.isdigit() or int(szoveg) < 1 or int(szoveg) > len(leirasok):
        print("Nincs ilyen sorszámú jegy.")
    else:
        index = int(szoveg) - 1
        prioritasok.pop(index)
        print(f"Lezárva: {leirasok.pop(index)}")


def main():
    leirasok = []
    prioritasok = []
    while True:
        print("\n1 - Új hibajegy\n2 - Hibajegyek listázása\n3 - Legsürgősebb jegy\n4 - Jegy lezárása\n0 - Kilépés")
        valasz = input("Választás: ")
        if valasz == "1":
            uj_jegy(leirasok, prioritasok)
        elif valasz == "2":
            jegyek_listazasa(leirasok, prioritasok)
        elif valasz == "3":
            j = legsurgosebb(leirasok, prioritasok)
            print(j if j != "" else "Nincs nyitott hibajegy.")
        elif valasz == "4":
            jegy_lezarasa(leirasok, prioritasok)
        elif valasz == "0":
            print("Viszlát!")
            break
        else:
            print("Ismeretlen menüpont.")


main()