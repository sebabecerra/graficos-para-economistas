"""Arma el proyecto de ejemplo del capítulo 4 (zip) en cada idioma, desde el código ya generado."""
import re, os, zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
V = {"es": dict(cod="codigo/cap04", dir="taller-tpm", c="codigo", d="datos", cr="crudos", li="limpios", g="graficos", csv="datos/tpm_banco_central.csv", raw="tpm_banco_central.csv", run="correr", s1="1_limpiar", s2="2_graficar", dl="0_bajar", limpio="tpm.csv", fig="tpm", falta="Faltan los datos: lee la parte Datos de LEEME.md", lee="LEEME.md", env=".env.ejemplo", bajar="bajar", api="tpm_api.csv", listo="Listo: ", fecha="fecha", soc="tasa"),
     "en": dict(cod="code/ch04", dir="rate-workshop", c="code", d="data", cr="raw", li="clean", g="charts", csv="data/policy_rate_raw.csv", raw="policy_rate_raw.csv", run="run", s1="1_clean", s2="2_chart", dl="0_download", limpio="rate.csv", fig="rate", falta="The data are missing: read the Data section of README.md", lee="README.md", env=".env.example", bajar="download", api="rate_api.csv", listo="Done: ", fecha="date", soc="rate")}
LEE = {"es": """# Taller: la tasa de política monetaria

Rehace el gráfico entero con un solo comando, desde esta carpeta:

    Rscript correr.R
    python correr.py

Basta con uno de los dos. El resultado queda en `graficos/`.

## Qué necesitas

- R 4.1 o superior con ggplot2, o Python 3.10 o superior con `pip install -r requirements.txt`.
- El archivo `datos/crudos/tpm_banco_central.csv`, que escribes tú (ver Datos). No necesitas clave ni internet.

## Qué hay en cada carpeta

- `datos/crudos/`: los datos tal como llegaron. No se editan a mano.
- `datos/limpios/`: los escribe el código. Se pueden borrar.
- `codigo/`: los pasos, numerados en orden.
- `graficos/`: el resultado. También se puede borrar.

## Datos

Banco Central de Chile, tasa de política monetaria. Cada fecha es el día en que empieza a regir la tasa.
El archivo no viene incluido, porque el banco pide autorización para distribuir su material. Copia la tabla
del capítulo 4 en `datos/crudos/tpm_banco_central.csv`: `fecha;tpm` en la primera línea y luego 14 filas
como `31 Jul 2023;10,25`. La última viene del comunicado del 15 de diciembre de 2026.

## Opcional: bajar la serie con la API

`codigo/0_bajar.R` y `codigo/0_bajar.py` (en R necesita jsonlite). Lee `.env.ejemplo` antes.
""", "en": """# Workshop: the monetary policy rate

Rebuild the whole chart with one command, from this folder:

    Rscript run.R
    python run.py

Either one is enough. The result is saved in `charts/`.

## What you need

- R 4.1 or later with ggplot2, or Python 3.10 or later with `pip install -r requirements.txt`.
- The file `data/raw/policy_rate_raw.csv`, which you type yourself (see Data). No key and no internet needed.

## What is in each folder

- `data/raw/`: the data as they arrived. Never edited by hand.
- `data/clean/`: written by the code. Safe to delete.
- `code/`: the steps, numbered in order.
- `charts/`: the result. Also safe to delete.

## Data

Central Bank of Chile, monetary policy rate. Each date is the day the rate takes effect.
The file is not included, because the bank requires permission to distribute its material. Copy the table
from chapter 4 into `data/raw/policy_rate_raw.csv`: `fecha;tpm` on the first line and then 14 rows
such as `31 Jul 2023;10,25`. The last one comes from the press release of 15 December 2026.

## Optional: download the series through the API

`code/0_download.R` and `code/0_download.py` (the R version needs jsonlite). Read `.env.example` first.
"""}
ENV = {"es": """# Copia estas líneas a un archivo que Git no suba y pon ahí tu clave.
# En R: archivo .Renviron en esta carpeta. En Python: exporta la variable antes de ejecutar.
BDE_TOKEN=escribe-aqui-tu-clave
""", "en": """# Copy these lines to a file that Git ignores and put your key there.
# In R: a .Renviron file in this folder. In Python: export the variable before running.
BDE_TOKEN=write-your-key-here
"""}

def trozos(p):
    d, k = {}, None
    for l in open(p, encoding="utf8"):
        m = re.match(r"## ---- \w+-(\w+) ----", l)
        if m: k = m.group(1); d[k] = ""
        elif k: d[k] += l
    return {a: b.strip() + "\n" for a, b in d.items()}

for g, v in V.items():
    R, P = trozos(f"{g}/{v['cod']}.R"), trozos(f"{g}/{v['cod']}.py")
    raw, lim = f"{v['d']}/{v['cr']}/{v['raw']}", f"{v['d']}/{v['li']}/{v['limpio']}"
    api = f"{v['d']}/{v['cr']}/{v['api']}"
    png = lambda x: f"{v['g']}/{v['fig']}-{x}.png"
    serie = '"F022.TPM.TIN.D001.NO.Z.D", "2023-07-31", "2026-12-29"'
    A = {
        v["lee"]: LEE[g], v["env"]: ENV[g], f"{v['d']}/{v['cr']}/.gitkeep": "",
        ".gitignore": f".env\n.Renviron\n.Rhistory\n.venv/\n__pycache__/\n{v['d']}/{v['li']}/*\n!{v['d']}/{v['li']}/.gitkeep\n{v['g']}/*\n!{v['g']}/.gitkeep\n",
        f"{v['d']}/{v['li']}/.gitkeep": "", f"{v['g']}/.gitkeep": "",
        "requirements.txt": "pandas>=2.2\nmatplotlib>=3.8\n",
        f"{v['run']}.R": f'for (paso in c("{v["s1"]}.R", "{v["s2"]}.R")) {{\n  source(file.path("{v["c"]}", paso), local = new.env())\n}}\ncat("{v["listo"]}{png("r")}\\n")\n'.replace("paso", "paso" if g == "es" else "step"),
        f"{v['run']}.py": f'import runpy\n\nfor paso in ("{v["s1"]}.py", "{v["s2"]}.py"):\n    runpy.run_path("{v["c"]}/" + paso)\nprint("{v["listo"]}{png("py")}")\n'.replace("paso", "paso" if g == "es" else "step"),
        f"{v['c']}/{v['s1']}.R": f'if (!file.exists("{raw}")) stop("{v["falta"]}")\n' + R["datos"].replace(v["csv"], raw).rsplit("print(", 1)[0] + "\n" + R["limpiar"].rsplit("tail(", 1)[0] + f'write.csv(tpm, "{lim}", row.names = FALSE)\n',
        f"{v['c']}/{v['s1']}.py": f'import os\n\nif not os.path.exists("{raw}"):\n    raise SystemExit("{v["falta"]}")\n' + P["datos"].replace(v["csv"], raw).rsplit("print(", 1)[0] + "\n" + P["limpiar"].rsplit("print(", 1)[0] + f'tpm.to_csv("{lim}", index=False)\n',
        f"{v['c']}/{v['s2']}.R": f'library(ggplot2)\ntpm <- read.csv("{lim}")\ntpm${v["fecha"]} <- as.Date(tpm${v["fecha"]})\n\n' + R["final"].rsplit("p2", 1)[0] + "\n" + R["guardar2"].replace(f"img/{v['cod'].split('/')[1]}-final-r.png", png("r")),
        f"{v['c']}/{v['s2']}.py": f'import matplotlib\nmatplotlib.use("agg")\nimport matplotlib.pyplot as plt\nimport pandas as pd\n\ntpm = pd.read_csv("{lim}", parse_dates=["{v["fecha"]}"])\n\n' + P["final"] + "\n" + P["guardar2"].replace(f"img/{v['cod'].split('/')[1]}-final-py.png", png("py")),
        f"{v['c']}/{v['dl']}.R": R["clave"] + f'\nwrite.csv({v["bajar"]}({serie}),\n          "{api}", row.names = FALSE)\n',
        f"{v['c']}/{v['dl']}.py": P["clave"].replace("from urllib.request import urlopen\n", "from urllib.request import urlopen\n\nimport pandas as pd\n") + f'\n{v["bajar"]}({serie}).to_csv("{api}", index=False)\n',
    }
    with zipfile.ZipFile(f"{g}/{v['cod'].split('/')[0]}/{v['dir']}.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for k in sorted(A):
            i = zipfile.ZipInfo(f"{v['dir']}/{k}", (2026, 12, 29, 0, 0, 0)); i.external_attr = 0o644 << 16; i.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(i, A[k])
