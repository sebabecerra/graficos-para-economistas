"""Datos simulados de los capítulos 4, 10, 12, 13, 14 y 16. Se generan desde cero, con semilla fija.
Simulated data for chapters 4, 10, 12, 13, 14 and 16, generated from scratch with a fixed seed.
Uso / Usage: python3 datos/simular.py   (escribe junto a este archivo / writes next to this file)"""
import csv, datetime, os
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def guardar(es, en, cab_es, cab_en, filas_es, filas_en):
    for f, c, d in ((es, cab_es, filas_es), (en, cab_en, filas_en)):
        with open(f, "w", encoding="utf8", newline="") as o:
            csv.writer(o, lineterminator="\n").writerows([c] + d)

# --- 4: tasa de política monetaria de un país inventado. Fechas y tamaños al azar, con el desorden de un archivo real:
#     meses en español, coma decimal y punto y coma. En los dos idiomas es el mismo archivo
g = np.random.default_rng(36)
MES = "Ene Feb Mar Abr May Jun Jul Ago Sep Oct Nov Dic".split()
def habil(d):
    while d.weekday() > 4:
        d += datetime.timedelta(days=1)
    return d
d, t = datetime.date(2023, 7, 26), 9.75
f = [(d, t)]
for i in range(12):  # seis bajas de tamaño variable y seis de un cuarto de punto, cada vez más espaciadas
    c = g.choice([0.25, 0.5, 0.75, 1.0], p=[0.1, 0.35, 0.35, 0.2]) if i < 6 else 0.25
    d = habil(d + datetime.timedelta(days=int(g.integers(35, 60) if i < 7 else g.integers(70, 150))))
    t -= c
    f.append((d, t))
d = habil(d + datetime.timedelta(days=364 + int(g.integers(-3, 8))))  # cerca de un año sin cambios y un alza
f.append((d, t + 0.25))
for a in ("tasa_simulada.csv", "policy_rate_simulated.csv"):
    with open(a, "w", encoding="utf8") as o:
        o.write("fecha;tpm\n" + "".join(f"{d.day} {MES[d.month - 1]} {d.year};{t:.2f}\n".replace(".", ",") for d, t in f))

# --- 10: índice de precios de un país inventado, junio de 2021 a noviembre de 2026
g = np.random.default_rng(30)
n = 78  # parte en junio de 2020, para tener doce meses de comparación
tendencia = np.interp(np.arange(n), [0, 8, 12, 20, 26, 32, 40, 48, 56, 62, 67, 72, 77],
                      [2.8, 4.0, 7.0, 12.0, 11.0, 6.0, 4.0, 4.6, 4.2, 3.4, 2.6, 4.6, 5.6]) / 12
temporada = np.array([0.25, 0.05, 0.35, 0.05, -0.05, -0.2, 0.1, 0, 0.25, 0.1, -0.15, -0.4])  # enero a diciembre
mensual = tendencia + (temporada - temporada.mean())[(np.arange(n) + 5) % 12] + g.normal(0, 0.15, n)
nivel = np.cumprod(1 + mensual / 100)
fechas = [datetime.date(2020 + (5 + i) // 12, (5 + i) % 12 + 1, 1) for i in range(n)]
b2023 = nivel[[d.year == 2023 for d in fechas]].mean()
f = []
for i in range(12, n):
    d, nueva = fechas[i], fechas[i].year >= 2024  # en enero de 2024 cambia la base y el índice vuelve a cerca de 100
    v = 100 * nivel[i] / b2023 if nueva else 131.5 * nivel[i] / b2023
    f.append([d, "" if i < 22 else f"{v:.2f}", 2023 if nueva else 2018,
              round(100 * (nivel[i] / nivel[i - 1] - 1), 1), round(100 * (nivel[i] / nivel[i - 12] - 1), 1)])
guardar("ipc_simulado.csv", "cpi_simulated.csv", ["fecha", "indice", "base", "var_mensual", "var_12m"],
        ["date", "index", "base", "monthly", "annual"], f, f)

# --- 12: 150 retornos anuales de un índice inventado: años corrientes y, uno de cada seis, años malos
g = np.random.default_rng(12)
malo = g.random(150) < 1 / 6
r = np.round(np.where(malo, g.normal(-14, 14, 150), g.normal(14, 13, 150)), 1)
f = [[i + 1, v] for i, v in enumerate(r)]
guardar("retornos.csv", "returns.csv", ["anio", "retorno"], ["year", "return_pct"], f, f)

# --- 13: índice diario de incertidumbre de un país inventado, once años de 365 días
g = np.random.default_rng(13)
n = 11 * 365
base = np.zeros(n)
for i in range(1, n):  # nivel que se mueve despacio
    base[i] = 0.995 * base[i - 1] + g.normal(0, 0.014)
choques = [  # día, tamaño, cuántos días tarda en irse
    (95, 0.45, 40), (840, 0.55, 60), (960, 0.4, 30), (1610, 0.35, 45), (2330, 0.65, 70), (2745, 0.35, 30),
    (2830, 1.05, 260), (2975, 1.75, 210), (3090, 0.55, 45), (3230, 0.6, 60), (3480, 0.6, 90), (3710, 1.0, 80)]
for d, t, m in choques:
    k = np.arange(n - d)
    base[d:] += t * np.exp(-k / m) * (1 - np.exp(-(k + 1) / 6))
y = np.round(base - 0.15 + g.normal(0, 0.28, n), 3)
f = [[i + 1, v] for i, v in enumerate(y)]
guardar("incertidumbre.csv", "uncertainty.csv", ["dia", "indice"], ["day", "index"], f, f)

# --- 14: red de fondos inventados de 40 administradoras inventadas
g = np.random.default_rng(14)
adm = [f"G{i + 1:02d}" for i in range(40)]
peso = 1 / (np.arange(40) + 4) ** 1.15
peso /= peso.sum()
tipos = ["mutuo"] * 360 + ["inversion"] * 330 + ["privado"] * 50
nodos, cuenta = [], {}
for t in tipos:
    a = "" if t == "privado" else adm[g.choice(40, p=peso)]
    k = a or "P"
    cuenta[k] = cuenta.get(k, 0) + 1
    nodos.append([f"{k}-{cuenta[k]:02d}", a, t])
idx = {t: [i for i, x in enumerate(nodos) if x[2] == t] for t in ("mutuo", "inversion", "privado")}
pares = [("mutuo", "mutuo", 0.51), ("mutuo", "inversion", 0.21), ("inversion", "inversion", 0.13),
         ("inversion", "mutuo", 0.10), ("inversion", "privado", 0.05)]
invierte = g.pareto(3, len(nodos)) + 0.1   # unos pocos fondos invierten en muchos otros
recibe = g.pareto(2.2, len(nodos)) + 0.08     # y unos pocos reciben a muchos
vistos, arcos = set(), []
while len(arcos) < 1500:
    o, d, _ = pares[g.choice(5, p=[p[2] for p in pares])]
    po = invierte[idx[o]]
    i = g.choice(idx[o], p=po / po.sum())
    c = idx[d]
    if d != "privado" and g.random() < 0.8:  # casi siempre, dentro de la misma administradora
        c = [j for j in c if nodos[j][1] == nodos[i][1]]
    c = [j for j in c if j != i and (i, j) not in vistos]
    if not c:
        continue
    pd_ = recibe[c]
    j = g.choice(c, p=pd_ / pd_.sum())
    vistos.add((i, j))
    arcos.append([nodos[i][0], nodos[j][0], round(float(min(95, 100 * g.beta(0.8, 9) + 0.1)), 1)])
total = {}
for a, _, p in arcos:
    total[a] = total.get(a, 0) + p
arcos = [[a, b, round(p * min(1, 95 / total[a]), 1)] for a, b, p in arcos]  # ninguna cartera pasa de 95%
con = {a for x in arcos for a in x[:2]}
nodos = [x for x in nodos if x[0] in con]
tr = {"mutuo": "mutual", "inversion": "investment", "privado": "private"}
guardar("red_fondos.csv", "fund_nodes.csv", ["fondo", "administradora", "tipo"], ["fund", "manager", "type"],
        nodos, [[a, b, tr[c]] for a, b, c in nodos])
guardar("red_inversiones.csv", "fund_edges.csv", ["desde", "hacia", "porcentaje"], ["from", "to", "percent"], arcos, arcos)

# --- 16: ventas del año de 30 empresas inventadas en seis sectores, en millones
g = np.random.default_rng(16)
sectores = [("Comercio", "Retail", 9), ("Alimentos", "Food", 7), ("Construcción", "Construction", 5), ("Transporte", "Transport", 4),
            ("Energía", "Energy", 3), ("Puertos", "Ports", 2)]
es, en, k = [], [], 0
for s, t, m in sectores:
    v = np.round(np.exp(g.normal(4.6, 0.55, m)))
    if s == "Energía":
        v = np.array([910, 61, 38])  # una empresa enorme y dos chicas / one giant and two small ones
    if s == "Puertos":
        v = np.array([240, 172])
    for x in v:
        k += 1
        es.append([f"E{k:02d}", s, int(x)]); en.append([f"F{k:02d}", t, int(x)])
guardar("empresas.csv", "firms.csv", ["empresa", "sector", "ventas"], ["firm", "sector", "sales"], es, en)

# --- Curva de rendimiento: 240 meses de un país inventado, nueve plazos en meses
g = np.random.default_rng(163)
n = 240
plazos = np.array([1, 3, 6, 12, 24, 36, 48, 60, 120])
def ruido(rho, s):  # componente aleatorio que se mueve despacio
    e = np.zeros(n)
    for i in range(1, n):
        e[i] = rho * e[i - 1] + g.normal(0, s)
    return e
t = np.arange(1, n + 1)
corta = np.interp(t, [1, 38, 46, 62, 74, 100, 135, 158, 164, 176, 200, 209, 226, 240], [4.2, 7.4, 7.2, 1.5, 1.7, 4.8, 2.7, 2.9, 0.9, 1.0, 9.6, 9.3, 5.0, 4.5]) + ruido(0.9, 0.09)
nivel_largo = np.interp(t, [1, 45, 65, 110, 160, 172, 205, 240], [6.6, 6.9, 6.0, 5.3, 3.9, 4.6, 6.1, 5.9]) + ruido(0.93, 0.10)
joroba = np.interp(t, [1, 40, 62, 100, 160, 176, 190, 205, 240], [-1, -1.5, -3.5, -1, -1.5, -1.5, 1.5, -3.0, -1.4]) + ruido(0.85, 0.35)
x = 0.0609 * plazos
c1 = (1 - np.exp(-x)) / x
c2 = c1 - np.exp(-x)
tasas = nivel_largo[:, None] + np.outer(corta - nivel_largo, c1) + np.outer(joroba, c2) + g.normal(0, 0.07, (n, 9))
f = [[i + 1] + [f"{v:.2f}" for v in fila] for i, fila in enumerate(np.maximum(tasas, 0.05))]
guardar("tasas.csv", "yields.csv", ["mes"] + [f"m{p}" for p in plazos], ["month"] + [f"m{p}" for p in plazos], f, f)
