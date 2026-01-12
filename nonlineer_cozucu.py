from scipy.optimize import minimize
import numpy as np

class NonlineerCozucu:
    def __init__(self, amac_fonksiyonu, kisitlar, baslangic, problem_tipi="min"):
        self.amac_fonksiyonu = amac_fonksiyonu
        self.kisitlar = kisitlar
        self.baslangic = np.array(baslangic, dtype=float)
        self.problem_tipi = problem_tipi.lower()
        self.cozum = None
        self.optimal_deger = None
        self.cozuldu = False
        self.iterasyonlar = []

    def coz(self):
        if self.problem_tipi == "maks":
            hedef = lambda x: -self.amac_fonksiyonu(x)
        else:
            hedef = self.amac_fonksiyonu

        scipy_kisitlar = []
        for kisit in self.kisitlar:
            scipy_kisitlar.append({
                "type": kisit["tur"],
                "fun": kisit["fonksiyon"]
            })

        sinirlar = [(0, None) for _ in self.baslangic]

        def kayit(x):
            self.iterasyonlar.append(x.copy())

        sonuc = minimize(
            hedef,
            self.baslangic,
            method="SLSQP",
            constraints=scipy_kisitlar,
            bounds=sinirlar,
            callback=kayit,
            options={"maxiter": 100, "ftol": 1e-9}
        )

        if sonuc.success:
            self.cozum = sonuc.x
            self.optimal_deger = sonuc.fun
            if self.problem_tipi == "maks":
                self.optimal_deger = -self.optimal_deger
            self.cozuldu = True
            return True
        else:
            self.cozuldu = False
            return False

    def sonuc_al(self):
        if not self.cozuldu:
            return None

        sonuc = {
            "degiskenler": {},
            "optimal_deger": round(self.optimal_deger, 6),
            "problem_tipi": self.problem_tipi,
            "iterasyon_sayisi": len(self.iterasyonlar)
        }

        for i in range(len(self.cozum)):
            sonuc["degiskenler"][f"x{i + 1}"] = round(self.cozum[i], 6)

        return sonuc
