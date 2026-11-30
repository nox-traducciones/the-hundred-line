"""Hooks del kit para The Hundred Line (ver loc.json y lockit/corpus.py del kit).

La traducción vive en los TSV de translation/ (id, huella_jp, es), como siempre:
el kit la lee y la escribe por aquí, con las mismas reglas que `thl.py apply`.
"""
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import thldatos as td  # noqa: E402


def read_translation():
    """{clave: lo que muestra el juego} de las líneas que no están pendientes (como `thl.py progress`)."""
    return {r["key"]: r["es"] for r in td.lines() if r["estado"] != "pendiente"}


def write_translation(changes):
    """Guarda {clave: texto}; igual al inglés se guarda vacío (la línea queda como el original)."""
    by_file = defaultdict(dict)
    for key, es in changes.items():
        rel, row_id = td.split_key(key)
        by_file[rel][row_id] = es
    for rel, items in by_file.items():
        col = td.TEXT_COL[rel.parts[0]]
        game = td.original(rel)
        jp = td.japanese(rel)
        ours = td.load_es(rel)
        for row_id, es in items.items():
            if row_id not in game:
                raise SystemExit(f"{td.make_key(rel, row_id)}: no existe en el juego")
            if es is None:
                ours.pop(row_id, None)
                continue
            en = game[row_id][col]
            old = ours.get(row_id)
            if old and (old[1] or en) == es:
                continue  # sin cambios: no se toca la huella
            ours[row_id] = (td.jp_hash(jp[row_id][col] if row_id in jp else ""), "" if es == en else es)
        td.save_es(rel, ours)


def check(key, item, es):
    """Espacio en pantalla (T-3), con la misma medida que `thl.py check` (scripts/thlchecks.py), y el
    tartamudeo con la letra de la palabra (E-55)."""
    import thlchecks as tc
    out = [("tartamudeo", "E-55", f"«{s}»: la letra repetida no es la inicial de la palabra") for s in tc.stutter(es)]
    if key.startswith("message/"):
        n = tc.box_lines(es)
        if n > tc.BOX_LINES:
            out.append(("caja", "T-3", f"{n} renglones (máximo {tc.BOX_LINES}, {tc.BOX_WIDTH} caracteres por renglón)"))
        return out
    en = (item or {}).get("src") or (item or {}).get("en") or ""
    if "\n" in en.strip():
        we = max(len(x) for x in tc.visible(en).split("\n"))
        ws = max(len(x) for x in tc.visible(es).split("\n"))
        if ws > we * 1.1 + 2:
            out.append(("ancho", "T-3", f"renglón más largo: {ws} caracteres; el original, {we}"))
    return out


def accepted():
    """Los avisos ya revisados que no son errores (review/ignore.csv, los mismos que salta `thl.py check`)."""
    import csv
    names = {"peninsular": "regional"}  # el nombre de THL -> el del kit
    path = td.ROOT / "review" / "ignore.csv"
    if not path.exists():
        return []
    with open(path, newline="", encoding="utf-8") as f:
        return [(names.get(r["check"], r["check"]), r["key"]) for r in csv.DictReader(f)]


def excluded(key, item):
    """Como `thl.py progress`: solo cuentan las líneas con texto visible en el original."""
    return item is not None and not item.get("en", "").strip()
