import numpy as np

class SimplexCozucu:
    def __init__(self, amac_fonksiyonu, kisitlar, kisit_turleri, sag_taraf, problem_tipi="maks"):
        self.amac_fonksiyonu = np.array(amac_fonksiyonu, dtype=float)
        self.kisitlar = np.array(kisitlar, dtype=float)
        self.kisit_turleri = kisit_turleri
        self.sag_taraf = np.array(sag_taraf, dtype=float)
        self.problem_tipi = problem_tipi.lower()
        self.degisken_sayisi = len(amac_fonksiyonu)
        self.kisit_sayisi = len(kisitlar)
        self.tablo = None
        self.temel_degiskenler = []
        self.adimlar = []
        self.cozum = None
        self.optimal_deger = None
        self.cozuldu = False

    def tablo_olustur(self):
        aylak_sayisi = 0
        yapay_sayisi = 0
        yapay_indeksler = []

        for tur in self.kisit_turleri:
            if tur == "<=":
                aylak_sayisi += 1
            elif tur == ">=":
                aylak_sayisi += 1
                yapay_sayisi += 1
            elif tur == "=":
                yapay_sayisi += 1

        toplam_degisken = self.degisken_sayisi + aylak_sayisi + yapay_sayisi
        self.tablo = np.zeros((self.kisit_sayisi + 1, toplam_degisken + 1))

        if self.problem_tipi == "maks":
            self.tablo[0, :self.degisken_sayisi] = -self.amac_fonksiyonu
        else:
            self.tablo[0, :self.degisken_sayisi] = self.amac_fonksiyonu

        aylak_indeks = self.degisken_sayisi
        yapay_indeks = self.degisken_sayisi + aylak_sayisi

        for i in range(self.kisit_sayisi):
            self.tablo[i + 1, :self.degisken_sayisi] = self.kisitlar[i]
            self.tablo[i + 1, -1] = self.sag_taraf[i]

            if self.kisit_turleri[i] == "<=":
                self.tablo[i + 1, aylak_indeks] = 1
                self.temel_degiskenler.append(aylak_indeks)
                aylak_indeks += 1
            elif self.kisit_turleri[i] == ">=":
                self.tablo[i + 1, aylak_indeks] = -1
                aylak_indeks += 1
                self.tablo[i + 1, yapay_indeks] = 1
                yapay_indeksler.append(yapay_indeks)
                self.temel_degiskenler.append(yapay_indeks)
                yapay_indeks += 1
            elif self.kisit_turleri[i] == "=":
                self.tablo[i + 1, yapay_indeks] = 1
                yapay_indeksler.append(yapay_indeks)
                self.temel_degiskenler.append(yapay_indeks)
                yapay_indeks += 1

        if yapay_sayisi > 0:
            for yap_idx in yapay_indeksler:
                self.tablo[0, yap_idx] = 1000000

            for i, temel in enumerate(self.temel_degiskenler):
                if temel in yapay_indeksler:
                    self.tablo[0] -= 1000000 * self.tablo[i + 1]

        self.yapay_indeksler = yapay_indeksler
        self.adimlar.append(("Baslangic Tablosu", self.tablo.copy(), self.temel_degiskenler.copy()))

    def pivot_sec(self):
        amac_satiri = self.tablo[0, :-1]

        if np.all(amac_satiri >= -1e-10):
            return None, None

        pivot_sutun = np.argmin(amac_satiri)

        oranlar = []
        for i in range(1, self.tablo.shape[0]):
            if self.tablo[i, pivot_sutun] > 1e-10:
                oran = self.tablo[i, -1] / self.tablo[i, pivot_sutun]
                oranlar.append((oran, i))

        if not oranlar:
            return None, None

        oranlar.sort(key=lambda x: x[0])
        pivot_satir = oranlar[0][1]

        return pivot_satir, pivot_sutun

    def pivot_isle(self, pivot_satir, pivot_sutun):
        pivot_eleman = self.tablo[pivot_satir, pivot_sutun]
        self.tablo[pivot_satir] = self.tablo[pivot_satir] / pivot_eleman

        for i in range(self.tablo.shape[0]):
            if i != pivot_satir:
                carpan = self.tablo[i, pivot_sutun]
                self.tablo[i] = self.tablo[i] - carpan * self.tablo[pivot_satir]

        self.temel_degiskenler[pivot_satir - 1] = pivot_sutun

    def coz(self):
        self.tablo_olustur()
        iterasyon = 0
        maks_iterasyon = 100

        while iterasyon < maks_iterasyon:
            pivot_satir, pivot_sutun = self.pivot_sec()

            if pivot_satir is None:
                break

            self.pivot_isle(pivot_satir, pivot_sutun)
            iterasyon += 1
            self.adimlar.append((f"Iterasyon {iterasyon}", self.tablo.copy(), self.temel_degiskenler.copy()))

        for yapay in self.yapay_indeksler:
            if yapay in self.temel_degiskenler:
                idx = self.temel_degiskenler.index(yapay)
                if abs(self.tablo[idx + 1, -1]) > 1e-10:
                    self.cozuldu = False
                    return False

        self.cozum = np.zeros(self.degisken_sayisi)
        for i, temel in enumerate(self.temel_degiskenler):
            if temel < self.degisken_sayisi:
                self.cozum[temel] = self.tablo[i + 1, -1]

        if self.problem_tipi == "maks":
            self.optimal_deger = self.tablo[0, -1]
        else:
            self.optimal_deger = -self.tablo[0, -1]

        self.cozuldu = True
        return True

    def sonuc_al(self):
        if not self.cozuldu:
            return None

        sonuc = {
            "degiskenler": {},
            "optimal_deger": self.optimal_deger,
            "problem_tipi": self.problem_tipi,
            "adimlar": self.adimlar
        }

        for i in range(self.degisken_sayisi):
            sonuc["degiskenler"][f"x{i + 1}"] = round(self.cozum[i], 4)

        return sonuc
