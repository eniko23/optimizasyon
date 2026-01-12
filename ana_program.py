from simplex_cozucu import SimplexCozucu
from nonlineer_cozucu import NonlineerCozucu
from rapor_olustur import RaporOlusturucu
from ornek_problemler import tum_ornekler, tum_nonlineer_ornekler

def menu_goster():
    print("\n" + "=" * 50)
    print("OPTIMIZASYON PROGRAMI")
    print("=" * 50)
    print("1. Yeni Lineer Problem Gir")
    print("2. Ornek Lineer Problem Coz")
    print("3. Ornek Non-Lineer Problem Coz")
    print("4. Cikis")
    print("=" * 50)

def sayi_al(mesaj, tip=float):
    while True:
        try:
            return tip(input(mesaj))
        except ValueError:
            print("Gecersiz giris. Tekrar deneyin.")

def yeni_problem_gir():
    print("\n--- YENI LINEER PROBLEM GIRISI ---")

    tip_sec = input("Problem tipi (1: Maksimizasyon, 2: Minimizasyon): ")
    problem_tipi = "maks" if tip_sec == "1" else "min"

    degisken_sayisi = sayi_al("Degisken sayisi: ", int)
    kisit_sayisi = sayi_al("Kisit sayisi: ", int)

    print(f"\nAmac fonksiyonu katsayilarini girin (Z = c1*x1 + c2*x2 + ...):")
    amac_fonksiyonu = []
    for i in range(degisken_sayisi):
        katsayi = sayi_al(f"  x{i + 1} katsayisi: ")
        amac_fonksiyonu.append(katsayi)

    kisitlar = []
    kisit_turleri = []
    sag_taraf = []

    print(f"\nKisitlari girin:")
    for k in range(kisit_sayisi):
        print(f"\nKisit {k + 1}:")
        satir = []
        for i in range(degisken_sayisi):
            katsayi = sayi_al(f"  x{i + 1} katsayisi: ")
            satir.append(katsayi)
        kisitlar.append(satir)

        tur = input("  Kisit turu (1: <=, 2: >=, 3: =): ")
        if tur == "1":
            kisit_turleri.append("<=")
        elif tur == "2":
            kisit_turleri.append(">=")
        else:
            kisit_turleri.append("=")

        sag = sayi_al("  Sag taraf degeri: ")
        sag_taraf.append(sag)

    return {
        "amac_fonksiyonu": amac_fonksiyonu,
        "kisitlar": kisitlar,
        "kisit_turleri": kisit_turleri,
        "sag_taraf": sag_taraf,
        "problem_tipi": problem_tipi
    }

def ornek_lineer_sec():
    ornekler = tum_ornekler()

    print("\n--- LINEER ORNEK PROBLEMLER ---")
    for i, ornek in enumerate(ornekler):
        print(f"{i + 1}. {ornek['ad']}")
        print(f"   {ornek['aciklama']}")

    secim = sayi_al("\nSeciminiz: ", int)

    if 1 <= secim <= len(ornekler):
        return ornekler[secim - 1]
    else:
        print("Gecersiz secim.")
        return None

def ornek_nonlineer_sec():
    ornekler = tum_nonlineer_ornekler()

    print("\n--- NON-LINEER ORNEK PROBLEMLER ---")
    for i, ornek in enumerate(ornekler):
        print(f"{i + 1}. {ornek['ad']}")
        print(f"   {ornek['aciklama']}")

    secim = sayi_al("\nSeciminiz: ", int)

    if 1 <= secim <= len(ornekler):
        return ornekler[secim - 1]
    else:
        print("Gecersiz secim.")
        return None

def lineer_problem_coz(problem):
    print("\n--- LINEER COZUM BASLIYOR ---")

    cozucu = SimplexCozucu(
        problem["amac_fonksiyonu"],
        problem["kisitlar"],
        problem["kisit_turleri"],
        problem["sag_taraf"],
        problem["problem_tipi"]
    )

    basarili = cozucu.coz()

    if basarili:
        sonuc = cozucu.sonuc_al()

        print("\n--- SONUC ---")
        for degisken, deger in sonuc["degiskenler"].items():
            print(f"{degisken} = {deger}")

        tip_metin = "Zmax" if sonuc["problem_tipi"] == "maks" else "Zmin"
        print(f"\n{tip_metin} = {round(sonuc['optimal_deger'], 4)}")

        rapor = RaporOlusturucu(
            sonuc,
            problem["amac_fonksiyonu"],
            problem["kisitlar"],
            problem["kisit_turleri"],
            problem["sag_taraf"]
        )

        txt_yol = rapor.txt_rapor_olustur()
        html_yol = rapor.html_rapor_olustur()

        print(f"\nRaporlar olusturuldu:")
        print(f"  TXT: {txt_yol}")
        print(f"  HTML: {html_yol}")
    else:
        print("\nProblem cozulemedi. Kisitlar tutarsiz olabilir.")

def nonlineer_problem_coz(problem):
    print("\n--- NON-LINEER COZUM BASLIYOR ---")

    cozucu = NonlineerCozucu(
        problem["amac_fonksiyonu"],
        problem["kisitlar"],
        problem["baslangic"],
        problem["problem_tipi"]
    )

    basarili = cozucu.coz()

    if basarili:
        sonuc = cozucu.sonuc_al()

        print("\n--- SONUC ---")
        for degisken, deger in sonuc["degiskenler"].items():
            print(f"{degisken} = {deger}")

        tip_metin = "Zmax" if sonuc["problem_tipi"] == "maks" else "Zmin"
        print(f"\n{tip_metin} = {sonuc['optimal_deger']}")
        print(f"Iterasyon Sayisi: {sonuc['iterasyon_sayisi']}")
    else:
        print("\nProblem cozulemedi.")

def ana():
    while True:
        menu_goster()
        secim = input("Seciminiz: ")

        if secim == "1":
            problem = yeni_problem_gir()
            lineer_problem_coz(problem)
        elif secim == "2":
            problem = ornek_lineer_sec()
            if problem:
                lineer_problem_coz(problem)
        elif secim == "3":
            problem = ornek_nonlineer_sec()
            if problem:
                nonlineer_problem_coz(problem)
        elif secim == "4":
            print("\nProgram sonlandiriliyor...")
            break
        else:
            print("Gecersiz secim.")

if __name__ == "__main__":
    ana()
