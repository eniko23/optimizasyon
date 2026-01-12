from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import parse_qs, urlparse
from simplex_cozucu import SimplexCozucu
from nonlineer_cozucu import NonlineerCozucu
from ornek_problemler import tum_ornekler, tum_nonlineer_ornekler

class WebArayuz(BaseHTTPRequestHandler):
    def do_GET(self):
        yol = urlparse(self.path).path

        if yol == "/" or yol == "":
            self.ana_sayfa()
        elif yol == "/lineer":
            self.lineer_form()
        elif yol == "/nonlineer":
            self.nonlineer_sayfa()
        else:
            self.hata_404()

    def do_POST(self):
        uzunluk = int(self.headers["Content-Length"])
        veri = self.rfile.read(uzunluk).decode("utf-8")
        parametreler = parse_qs(veri)

        yol = urlparse(self.path).path

        if yol == "/lineer_coz":
            self.lineer_coz(parametreler)
        elif yol == "/nonlineer_coz":
            self.nonlineer_coz(parametreler)
        elif yol == "/nonlineer_coz_ozel":
            self.nonlineer_coz_ozel(parametreler)
        else:
            self.hata_404()

    def html_gonder(self, icerik):
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(icerik.encode("utf-8"))

    def hata_404(self):
        self.send_response(404)
        self.end_headers()
        self.wfile.write(b"Sayfa bulunamadi")

    def denklem_olustur(self, amac, tip):
        terimler = []
        for i, k in enumerate(amac):
            if k != 0:
                if k > 0 and i > 0:
                    terimler.append(f"+ {k}x{i+1}")
                elif k < 0:
                    terimler.append(f"- {abs(k)}x{i+1}")
                else:
                    terimler.append(f"{k}x{i+1}")
        tip_metin = "Zmax" if tip == "maks" else "Zmin"
        return f"{tip_metin} = {' '.join(terimler)}"

    def kisit_olustur(self, kisitlar, turler, sag):
        sonuc = []
        for j, satir in enumerate(kisitlar):
            terimler = []
            for i, k in enumerate(satir):
                if k != 0:
                    if k > 0 and i > 0:
                        terimler.append(f"+ {k}x{i+1}")
                    elif k < 0:
                        terimler.append(f"- {abs(k)}x{i+1}")
                    else:
                        terimler.append(f"{k}x{i+1}")
            sonuc.append(f"{' '.join(terimler)} {turler[j]} {sag[j]}")
        return "<br>".join(sonuc)

    def ana_sayfa(self):
        html = """<!DOCTYPE html>
<html>
<head>
<title>Optimizasyon</title>
</head>
<body>
<h1>Optimizasyon Programi</h1>
<hr>
<h2>Menu</h2>
<ul>
<li><a href="/lineer">Lineer Problem Coz</a></li>
<li><a href="/nonlineer">Non-Lineer Problem Coz</a></li>
</ul>
<hr>
<h2>Ornek Lineer Problemler</h2>
<table border="1">
<tr><th>No</th><th>Ad</th><th>Denklem</th><th>Kisitlar</th><th>Islem</th></tr>
"""
        ornekler = tum_ornekler()
        for i, o in enumerate(ornekler):
            denklem = self.denklem_olustur(o["amac_fonksiyonu"], o["problem_tipi"])
            kisitlar = self.kisit_olustur(o["kisitlar"], o["kisit_turleri"], o["sag_taraf"])
            html += f'<tr><td>{i+1}</td><td>{o["ad"]}</td><td>{denklem}</td><td>{kisitlar}</td>'
            html += f'<td><form method="post" action="/lineer_coz"><input type="hidden" name="ornek" value="{i}"><input type="submit" value="Coz"></form></td></tr>'
        html += """</table>
<hr>
<h2>Ornek Non-Lineer Problemler</h2>
<table border="1">
<tr><th>No</th><th>Ad</th><th>Denklem</th><th>Islem</th></tr>
"""
        nonlineer = tum_nonlineer_ornekler()
        for i, o in enumerate(nonlineer):
            html += f'<tr><td>{i+1}</td><td>{o["ad"]}</td><td>Zmin = x1^2 + x2^2 + x1*x2 - 4x1 - 5x2<br>Kisit: x1 + x2 &lt;= 6</td>'
            html += f'<td><form method="post" action="/nonlineer_coz"><input type="hidden" name="ornek" value="{i}"><input type="submit" value="Coz"></form></td></tr>'
        html += """</table>
</body>
</html>"""
        self.html_gonder(html)

    def lineer_form(self):
        html = """<!DOCTYPE html>
<html>
<head>
<title>Lineer Problem</title>
</head>
<body>
<h1>Lineer Problem Girisi</h1>
<a href="/">Ana Sayfa</a>
<hr>
<form method="post" action="/lineer_coz">
<p>Problem Tipi:
<select name="tip">
<option value="maks">Maksimizasyon</option>
<option value="min">Minimizasyon</option>
</select>
</p>
<p>Degisken Sayisi: <input type="number" name="degisken" value="2" min="1" max="10"></p>
<p>Kisit Sayisi: <input type="number" name="kisit" value="2" min="1" max="10"></p>
<hr>
<p>Amac Fonksiyonu (virgul ile ayir, ornek: 40,30):<br>
<input type="text" name="amac" size="50"></p>
<hr>
<p>Kisitlar (her satir bir kisit, ornek: 2,1,<=,100):<br>
<textarea name="kisitlar" rows="5" cols="50"></textarea></p>
<hr>
<input type="submit" value="Coz">
</form>
</body>
</html>"""
        self.html_gonder(html)

    def nonlineer_sayfa(self):
        html = """<!DOCTYPE html>
<html>
<head>
<title>Non-Lineer Problem</title>
</head>
<body>
<h1>Non-Lineer Problem Girisi</h1>
<a href="/">Ana Sayfa</a>
<hr>
<form method="post" action="/nonlineer_coz_ozel">
<p>Problem Tipi:
<select name="tip">
<option value="min">Minimizasyon</option>
<option value="maks">Maksimizasyon</option>
</select>
</p>
<hr>
<h3>Amac Fonksiyonu</h3>
<p>Kuadratik form: a*x1^2 + b*x2^2 + c*x1*x2 + d*x1 + e*x2</p>
<table border="0">
<tr><td>a (x1^2 katsayisi):</td><td><input type="text" name="a" value="1" size="10"></td></tr>
<tr><td>b (x2^2 katsayisi):</td><td><input type="text" name="b" value="1" size="10"></td></tr>
<tr><td>c (x1*x2 katsayisi):</td><td><input type="text" name="c" value="1" size="10"></td></tr>
<tr><td>d (x1 katsayisi):</td><td><input type="text" name="d" value="-4" size="10"></td></tr>
<tr><td>e (x2 katsayisi):</td><td><input type="text" name="e" value="-5" size="10"></td></tr>
</table>
<hr>
<h3>Kisit</h3>
<p>Form: x1 + x2 &lt;= sag_taraf</p>
<p>Sag taraf degeri: <input type="text" name="sag" value="6" size="10"></p>
<hr>
<h3>Baslangic Noktalari</h3>
<p>x1 baslangic: <input type="text" name="x1_bas" value="0" size="10"></p>
<p>x2 baslangic: <input type="text" name="x2_bas" value="0" size="10"></p>
<hr>
<input type="submit" value="Coz">
</form>
<hr>
<p><a href="/">Ornek Problemlere Don</a></p>
</body>
</html>"""
        self.html_gonder(html)

    def lineer_coz(self, p):
        html = """<!DOCTYPE html>
<html>
<head>
<title>Sonuc</title>
</head>
<body>
<h1>Lineer Problem Sonucu</h1>
<a href="/">Ana Sayfa</a>
<hr>
"""
        problem = None
        try:
            if "ornek" in p:
                idx = int(p["ornek"][0])
                ornekler = tum_ornekler()
                problem = ornekler[idx]
                amac = problem["amac_fonksiyonu"]
                kisitlar = problem["kisitlar"]
                kisit_turleri = problem["kisit_turleri"]
                sag_taraf = problem["sag_taraf"]
                tip = problem["problem_tipi"]
                html += f"<h2>{problem['ad']}</h2>"
                html += f"<p><i>{problem['aciklama']}</i></p>"
            else:
                tip = p["tip"][0]
                amac_str = p["amac"][0]
                amac = [float(x.strip()) for x in amac_str.split(",")]
                kisitlar_str = p["kisitlar"][0].strip().split("\n")
                kisitlar = []
                kisit_turleri = []
                sag_taraf = []
                for satir in kisitlar_str:
                    parcalar = [x.strip() for x in satir.split(",")]
                    katsayilar = [float(x) for x in parcalar[:-2]]
                    kisitlar.append(katsayilar)
                    kisit_turleri.append(parcalar[-2])
                    sag_taraf.append(float(parcalar[-1]))

            if problem and "degisken_aciklama" in problem:
                html += "<h3>Degisken Aciklamalari</h3>"
                html += "<table border='1'>"
                html += "<tr><th>Degisken</th><th>Aciklama</th></tr>"
                for deg, acik in problem["degisken_aciklama"].items():
                    html += f"<tr><td>{deg}</td><td>{acik}</td></tr>"
                html += "</table>"

            if problem and "kisit_aciklama" in problem:
                html += "<h3>Kisit Aciklamalari</h3>"
                html += "<table border='1'>"
                html += "<tr><th>Kisit No</th><th>Aciklama</th></tr>"
                for i, acik in enumerate(problem["kisit_aciklama"]):
                    html += f"<tr><td>{i+1}</td><td>{acik}</td></tr>"
                html += "</table>"

            cozucu = SimplexCozucu(amac, kisitlar, kisit_turleri, sag_taraf, tip)
            basarili = cozucu.coz()

            if basarili:
                sonuc = cozucu.sonuc_al()
                html += "<h3>Cozum Sonuclari</h3>"
                html += "<table border='1'>"
                if problem and "degisken_aciklama" in problem:
                    html += "<tr><th>Degisken</th><th>Deger</th><th>Anlami</th></tr>"
                    for d, v in sonuc["degiskenler"].items():
                        acik = problem["degisken_aciklama"].get(d, "")
                        html += f"<tr><td>{d}</td><td>{v}</td><td>{acik}</td></tr>"
                else:
                    html += "<tr><th>Degisken</th><th>Deger</th></tr>"
                    for d, v in sonuc["degiskenler"].items():
                        html += f"<tr><td>{d}</td><td>{v}</td></tr>"
                html += "</table>"
                tip_metin = "Zmax" if sonuc["problem_tipi"] == "maks" else "Zmin"
                html += f"<h3>{tip_metin} = {round(sonuc['optimal_deger'], 4)}</h3>"
            else:
                html += "<p>Problem cozulemedi.</p>"
        except Exception as e:
            html += f"<p>Hata: {str(e)}</p>"

        html += "</body></html>"
        self.html_gonder(html)

    def nonlineer_coz(self, p):
        html = """<!DOCTYPE html>
<html>
<head>
<title>Sonuc</title>
</head>
<body>
<h1>Non-Lineer Problem Sonucu</h1>
<a href="/">Ana Sayfa</a>
<hr>
"""
        try:
            idx = int(p["ornek"][0])
            ornekler = tum_nonlineer_ornekler()
            problem = ornekler[idx]

            html += f"<h2>{problem['ad']}</h2>"
            html += f"<p><i>{problem['aciklama']}</i></p>"

            html += "<h3>Problem Tanimi</h3>"
            html += "<p>Zmin = x1^2 + x2^2 + x1*x2 - 4x1 - 5x2</p>"
            html += "<p>Kisit: x1 + x2 &lt;= 6</p>"

            if "degisken_aciklama" in problem:
                html += "<h3>Degisken Aciklamalari</h3>"
                html += "<table border='1'>"
                html += "<tr><th>Degisken</th><th>Aciklama</th></tr>"
                for deg, acik in problem["degisken_aciklama"].items():
                    html += f"<tr><td>{deg}</td><td>{acik}</td></tr>"
                html += "</table>"

            cozucu = NonlineerCozucu(
                problem["amac_fonksiyonu"],
                problem["kisitlar"],
                problem["baslangic"],
                problem["problem_tipi"]
            )
            basarili = cozucu.coz()

            if basarili:
                sonuc = cozucu.sonuc_al()
                html += "<h3>Cozum Sonuclari</h3>"
                html += "<table border='1'>"
                if "degisken_aciklama" in problem:
                    html += "<tr><th>Degisken</th><th>Deger</th><th>Anlami</th></tr>"
                    for d, v in sonuc["degiskenler"].items():
                        acik = problem["degisken_aciklama"].get(d, "")
                        html += f"<tr><td>{d}</td><td>{v}</td><td>{acik}</td></tr>"
                else:
                    html += "<tr><th>Degisken</th><th>Deger</th></tr>"
                    for d, v in sonuc["degiskenler"].items():
                        html += f"<tr><td>{d}</td><td>{v}</td></tr>"
                html += "</table>"
                tip_metin = "Zmax" if sonuc["problem_tipi"] == "maks" else "Zmin"
                html += f"<h3>{tip_metin} = {sonuc['optimal_deger']}</h3>"
                html += f"<p>Iterasyon Sayisi: {sonuc['iterasyon_sayisi']}</p>"
            else:
                html += "<p>Problem cozulemedi.</p>"
        except Exception as e:
            html += f"<p>Hata: {str(e)}</p>"

        html += "</body></html>"
        self.html_gonder(html)

    def nonlineer_coz_ozel(self, p):
        html = """<!DOCTYPE html>
<html>
<head>
<title>Non-Lineer Sonuc</title>
</head>
<body>
<h1>Non-Lineer Problem Sonucu</h1>
<a href="/">Ana Sayfa</a>
<hr>
"""
        try:
            a = float(p["a"][0])
            b = float(p["b"][0])
            c = float(p["c"][0])
            d = float(p["d"][0])
            e = float(p["e"][0])
            sag = float(p["sag"][0])
            x1_bas = float(p["x1_bas"][0])
            x2_bas = float(p["x2_bas"][0])
            tip = p["tip"][0]

            def amac(x):
                return a*x[0]**2 + b*x[1]**2 + c*x[0]*x[1] + d*x[0] + e*x[1]

            def kisit(x):
                return sag - x[0] - x[1]

            html += "<h2>Girilen Problem</h2>"
            if tip == "min":
                html += f"<p>Zmin = {a}*x1^2 + {b}*x2^2 + {c}*x1*x2 + {d}*x1 + {e}*x2</p>"
            else:
                html += f"<p>Zmax = {a}*x1^2 + {b}*x2^2 + {c}*x1*x2 + {d}*x1 + {e}*x2</p>"
            html += f"<p>Kisit: x1 + x2 &lt;= {sag}</p>"
            html += f"<p>Baslangic: x1={x1_bas}, x2={x2_bas}</p>"

            cozucu = NonlineerCozucu(
                amac,
                [{"tur": "ineq", "fonksiyon": kisit}],
                [x1_bas, x2_bas],
                tip
            )
            basarili = cozucu.coz()

            if basarili:
                sonuc = cozucu.sonuc_al()
                html += "<h3>Cozum Sonuclari</h3>"
                html += "<table border='1'>"
                html += "<tr><th>Degisken</th><th>Deger</th></tr>"
                for deg, val in sonuc["degiskenler"].items():
                    html += f"<tr><td>{deg}</td><td>{val}</td></tr>"
                html += "</table>"
                tip_metin = "Zmax" if sonuc["problem_tipi"] == "maks" else "Zmin"
                html += f"<h3>{tip_metin} = {sonuc['optimal_deger']}</h3>"
                html += f"<p>Iterasyon Sayisi: {sonuc['iterasyon_sayisi']}</p>"
            else:
                html += "<p>Problem cozulemedi.</p>"
        except Exception as ex:
            html += f"<p>Hata: {str(ex)}</p>"

        html += "</body></html>"
        self.html_gonder(html)

def sunucu_baslat(port=8080):
    adres = ("", port)
    sunucu = HTTPServer(adres, WebArayuz)
    print(f"Sunucu baslatildi: http://localhost:{port}")
    sunucu.serve_forever()

if __name__ == "__main__":
    sunucu_baslat()
