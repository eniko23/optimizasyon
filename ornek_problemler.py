def ornek_1_uretim():
    return {
        "ad": "Uretim Planlama Problemi",
        "aciklama": "Bir fabrika iki urun uretiyor. Kar maksimizasyonu.",
        "amac_fonksiyonu": [40, 30],
        "kisitlar": [
            [2, 1],
            [1, 3],
            [1, 1]
        ],
        "kisit_turleri": ["<=", "<=", "<="],
        "sag_taraf": [100, 90, 50],
        "problem_tipi": "maks",
        "degisken_aciklama": {
            "x1": "Urun A uretim miktari (adet)",
            "x2": "Urun B uretim miktari (adet)"
        },
        "katsayi_aciklama": {
            "40": "Urun A birim kari (TL)",
            "30": "Urun B birim kari (TL)"
        },
        "kisit_aciklama": [
            "Hammadde A kapasitesi (kg)",
            "Hammadde B kapasitesi (kg)",
            "Isgucu kapasitesi (saat)"
        ]
    }

def ornek_2_maliyet():
    return {
        "ad": "Maliyet Minimizasyonu Problemi",
        "aciklama": "Minimum maliyetle uretim planlama.",
        "amac_fonksiyonu": [20, 25],
        "kisitlar": [
            [1, 2],
            [3, 2],
            [1, 0]
        ],
        "kisit_turleri": [">=", ">=", ">="],
        "sag_taraf": [10, 18, 4],
        "problem_tipi": "min",
        "degisken_aciklama": {
            "x1": "A urununden uretim miktari",
            "x2": "B urununden uretim miktari"
        },
        "katsayi_aciklama": {
            "20": "A urunu birim maliyeti (TL)",
            "25": "B urunu birim maliyeti (TL)"
        },
        "kisit_aciklama": [
            "Minimum siparis gereksinimi 1",
            "Minimum siparis gereksinimi 2",
            "A urununden minimum miktar"
        ]
    }

def ornek_3_kaynak():
    return {
        "ad": "Kaynak Dagilimi Problemi",
        "aciklama": "Sinirli kaynaklarla maksimum verim.",
        "amac_fonksiyonu": [5, 4, 3],
        "kisitlar": [
            [2, 3, 1],
            [4, 2, 3],
            [3, 1, 2]
        ],
        "kisit_turleri": ["<=", "<=", "<="],
        "sag_taraf": [30, 40, 35],
        "problem_tipi": "maks",
        "degisken_aciklama": {
            "x1": "Proje A'ya ayrilan kaynak",
            "x2": "Proje B'ye ayrilan kaynak",
            "x3": "Proje C'ye ayrilan kaynak"
        },
        "katsayi_aciklama": {
            "5": "Proje A birim getirisi",
            "4": "Proje B birim getirisi",
            "3": "Proje C birim getirisi"
        },
        "kisit_aciklama": [
            "Butce siniri (TL)",
            "Personel kapasitesi (saat)",
            "Ekipman kapasitesi (saat)"
        ]
    }

def ornek_4_diyet():
    return {
        "ad": "Diyet Problemi",
        "aciklama": "Minimum maliyetle beslenme gereksinimleri.",
        "amac_fonksiyonu": [2, 3, 4],
        "kisitlar": [
            [1, 2, 1],
            [2, 1, 3],
            [1, 1, 2]
        ],
        "kisit_turleri": [">=", ">=", "="],
        "sag_taraf": [8, 10, 6],
        "problem_tipi": "min",
        "degisken_aciklama": {
            "x1": "Elma porsiyon sayisi",
            "x2": "Yogurt porsiyon sayisi",
            "x3": "Ekmek porsiyon sayisi"
        },
        "katsayi_aciklama": {
            "2": "Elma birim fiyati (TL)",
            "3": "Yogurt birim fiyati (TL)",
            "4": "Ekmek birim fiyati (TL)"
        },
        "kisit_aciklama": [
            "Gunluk vitamin ihtiyaci (birim)",
            "Gunluk protein ihtiyaci (birim)",
            "Gunluk kalori ihtiyaci (birim)"
        ]
    }

def ornek_5_tasima():
    return {
        "ad": "Tasima Problemi",
        "aciklama": "Lojistik maliyet minimizasyonu.",
        "amac_fonksiyonu": [8, 6, 10, 9],
        "kisitlar": [
            [1, 1, 0, 0],
            [0, 0, 1, 1],
            [1, 0, 1, 0],
            [0, 1, 0, 1]
        ],
        "kisit_turleri": ["<=", "<=", "=", "="],
        "sag_taraf": [100, 120, 80, 70],
        "problem_tipi": "min",
        "degisken_aciklama": {
            "x1": "Depo1 -> Magaza1 tasima miktari",
            "x2": "Depo1 -> Magaza2 tasima miktari",
            "x3": "Depo2 -> Magaza1 tasima miktari",
            "x4": "Depo2 -> Magaza2 tasima miktari"
        },
        "katsayi_aciklama": {
            "8": "Depo1-Magaza1 birim tasima maliyeti",
            "6": "Depo1-Magaza2 birim tasima maliyeti",
            "10": "Depo2-Magaza1 birim tasima maliyeti",
            "9": "Depo2-Magaza2 birim tasima maliyeti"
        },
        "kisit_aciklama": [
            "Depo 1 kapasitesi",
            "Depo 2 kapasitesi",
            "Magaza 1 talebi",
            "Magaza 2 talebi"
        ]
    }

def tum_ornekler():
    return [
        ornek_1_uretim(),
        ornek_2_maliyet(),
        ornek_3_kaynak(),
        ornek_4_diyet(),
        ornek_5_tasima()
    ]

def ornek_6_nonlineer():
    def amac(x):
        return x[0]**2 + x[1]**2 + x[0]*x[1] - 4*x[0] - 5*x[1]

    def kisit_1(x):
        return 6 - x[0] - x[1]

    return {
        "ad": "Kuadratik Optimizasyon Problemi",
        "aciklama": "Dogrusal olmayan (non-lineer) minimizasyon.",
        "amac_fonksiyonu": amac,
        "kisitlar": [
            {"tur": "ineq", "fonksiyon": kisit_1}
        ],
        "baslangic": [0.0, 0.0],
        "problem_tipi": "min",
        "lineer": False,
        "degisken_aciklama": {
            "x1": "Karar degiskeni 1",
            "x2": "Karar degiskeni 2"
        }
    }

def tum_nonlineer_ornekler():
    return [
        ornek_6_nonlineer()
    ]
