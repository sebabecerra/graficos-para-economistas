"""Genera el código de cada capítulo en es/en desde codigo/capNN y ejecuta los guiones."""
import subprocess, os, re, sys, glob, shutil
from concurrent.futures import ThreadPoolExecutor
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
solo = sys.argv[1:]  # por ejemplo: python3 codigo/generar.py cap01
tareas = []
for carpeta in sorted(glob.glob("codigo/cap[0-9][0-9]")):
    if solo and os.path.basename(carpeta) not in solo:
        continue
    D = [l.split("|") for l in open(f"{carpeta}/textos.txt", encoding="utf8").read().strip().split("\n")]
    for i, lang in ((1, "es"), (2, "en")):
        m = {r[0]: r[i] for r in D}
        m["out"] = "img"
        cod = {"es": "codigo", "en": "code"}[lang]; dat = {"es": "datos", "en": "data"}[lang]
        for d in (cod, dat, "img"):
            os.makedirs(f"{lang}/{d}", exist_ok=True)
        for k in ("csv", "csv2", "csv3"):  # hasta tres archivos de datos por capítulo
            c = m.get(k, "-/-").split("/")[1]
            if c != "-":
                shutil.copyfile(f"datos/{c}", f"{lang}/{dat}/{c}")
        for ext, prog in (("R", "Rscript"), ("py", sys.executable)):
            t = open(f"{carpeta}/plantilla.{ext}", encoding="utf8").read()
            t = re.sub(r"\{\{(\w+)\}\}", lambda k: m[k.group(1)].replace("\\\\n", "\\n"), t)
            open(f"{lang}/{cod}/{m['f']}.{ext}", "w", encoding="utf8").write(t)
            tareas.append((lang, [prog, f"{cod}/{m['f']}.{ext}"]))
def correr(t):
    r = subprocess.run(t[1], cwd=t[0], capture_output=True, text=True, env={**os.environ, "MPLBACKEND": "agg", "LC_ALL": "C.UTF-8"})
    return t, r
with ThreadPoolExecutor(4) as ex:
    # primero R y después Python: en el capítulo 18 los dos usan los mismos archivos de paso
    for programa in ("Rscript", sys.executable):
        for t, r in ex.map(correr, [t for t in tareas if t[1][0] == programa]):
            print("==", *t, r.returncode, r.stderr[-800:])
            if r.returncode: sys.exit(1)
