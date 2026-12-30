"""Datos simulados de los capítulos 12, 13, 14 y 16. Se generan desde cero, con semilla fija.
Simulated data for chapters 12, 13, 14 and 16, generated from scratch with a fixed seed.
Uso / Usage: python3 datos/simular.py   (escribe junto a este archivo / writes next to this file)"""
import csv, os
import numpy as np

os.chdir(os.path.dirname(os.path.abspath(__file__)))

def guardar(es, en, cab_es, cab_en, filas_es, filas_en):
    for f, c, d in ((es, cab_es, filas_es), (en, cab_en, filas_en)):
        with open(f, "w", encoding="utf8", newline="") as o:
            csv.writer(o, lineterminator="\n").writerows([c] + d)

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
