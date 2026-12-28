#!/usr/bin/env python3
"""Contador DNIT PY — extracto local de Open Food Facts (Paraguay y Argentina) para autocompletar productos sin internet.

Fuente: export Parquet oficial de Open Food Facts en Hugging Face (dataset «openfoodfacts/product-database»):
  food.parquet (Open Food Facts), beauty.parquet (Open Beauty Facts) y petfood.parquet (Open Pet Food Facts).
No usa la API de búsqueda (tiene límite de frecuencia): lee los archivos completos, solo las columnas necesarias.

Filtro: producto NO obsoleto, código GTIN válido (8/12/13/14 dígitos con dígito de control correcto), con nombre, y
  countries_tags contiene en:paraguay o en:argentina, o el código empieza con 784 (GS1 Paraguay) o 779 (GS1 Argentina)
  (también con el 0 inicial de los códigos normalizados a 13/14 dígitos: 0784…, 0779…).
Campos: código, nombre (español preferido; si no, el principal), marca (la primera), cantidad/presentación y países
(bit 1 = Paraguay, bit 2 = Argentina; por etiqueta de país o por prefijo GS1). Sin imágenes ni ningún otro dato.

Salida: SQLite (tabla productos, WITHOUT ROWID) comprimido con gzip -9 → asset de la app
  mobile/assets/off/off_py_ar.sqlite.gz
Licencia del extracto: ODbL 1.0 (base de datos derivada de Open Food Facts). Contenido de cada registro: DbCL 1.0.

Uso (reproducible):
  pip install pyarrow
  python3 tools/off_extract.py --descargar DIR_TMP      # baja food/beauty/petfood.parquet (~8 GB) a DIR_TMP
  python3 tools/off_extract.py --entrada DIR_TMP --salida mobile/assets/off/off_py_ar.sqlite.gz
"""
import argparse, datetime, gzip, json, os, re, shutil, sqlite3, subprocess, sys

import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

HF = 'https://huggingface.co/datasets/openfoodfacts/product-database/resolve/main/'
ARCHIVOS = [('food.parquet', 'off'), ('beauty.parquet', 'obf'), ('petfood.parquet', 'opff')]
FUENTE_ID = {'off': 1, 'obf': 2, 'opff': 3}
COLS = ['code', 'product_name', 'brands', 'quantity', 'countries_tags', 'obsolete']
COD_OK = re.compile(r'^\d{8,14}$')


def gtin_valido(c):
    """Dígito de control GS1 (EAN-8, UPC-A, EAN-13, GTIN-14). Descarta códigos inventados o mal tipeados."""
    if len(c) not in (8, 12, 13, 14) or not c.isdigit() or set(c) == {'0'}:
        return False
    d = [int(x) for x in c]
    s = sum(v * (3 if i % 2 == 0 else 1) for i, v in enumerate(reversed(d[:-1])))
    return (10 - s % 10) % 10 == d[-1]


def limpiar(s, n):
    s = re.sub(r'\s+', ' ', (s or '').strip())
    return s[:n].strip()


def nombre_de(pn):
    if not pn:
        return ''
    por = {}
    for e in pn:
        t = (e.get('text') or '').strip()
        if t and e.get('lang') not in por:
            por[e.get('lang')] = t
    for l in ('es', 'main'):
        if por.get(l):
            return por[l]
    return next(iter(por.values()), '')


def paises_de(code, tags):
    tags = tags or []
    b = 0
    c = code.lstrip('0') if len(code) > 13 or (len(code) == 13 and code.startswith('0')) else code
    if 'en:paraguay' in tags or c.startswith('784'):
        b |= 1
    if 'en:argentina' in tags or c.startswith('779'):
        b |= 2
    return b


def descargar(dir_tmp):
    os.makedirs(dir_tmp, exist_ok=True)
    for a, _ in ARCHIVOS:
        subprocess.run(['curl', '-sSL', '--retry', '3', '-o', os.path.join(dir_tmp, a), HF + a], check=True)


def extraer(dir_in, salida):
    filas = {}
    cont = {}
    for archivo, fuente in ARCHIVOS:
        ruta = os.path.join(dir_in, archivo)
        if not os.path.exists(ruta):
            print('falta', ruta, '(se omite)')
            continue
        f = pq.ParquetFile(ruta)
        n = 0
        for i in range(f.metadata.num_row_groups):
            t = f.read_row_group(i, columns=COLS)
            # prefiltro vectorizado (país o prefijo GS1); el filtro exacto se repite abajo fila por fila
            code = pc.fill_null(t['code'], '')
            m = pc.match_substring_regex(code, r'^0{0,2}(784|779)')
            tags = t['countries_tags']
            flat = pc.list_flatten(tags)
            idx = pc.list_parent_indices(tags)
            hit = pc.filter(idx, pc.is_in(flat, pa.array(['en:paraguay', 'en:argentina'])))
            if len(hit):
                mask_c = pc.is_in(pa.array(range(t.num_rows), pa.int64()), pc.cast(pc.unique(hit), pa.int64()))
                m = pc.or_(m, mask_c)
            t = t.filter(pc.fill_null(m, False))
            for r in t.to_pylist():
                code = (r['code'] or '').strip()
                if r.get('obsolete') or not COD_OK.match(code) or not gtin_valido(code) or code in filas:
                    continue
                p = paises_de(code, r['countries_tags'])
                if not p:
                    continue
                nombre = limpiar(nombre_de(r['product_name']), 80)
                if len(nombre) < 2:
                    continue
                marca = limpiar((r['brands'] or '').split(',')[0], 40)
                cantidad = limpiar(r['quantity'], 30)
                filas[code] = (code, nombre, marca, cantidad, p, FUENTE_ID[fuente])
                n += 1
        cont[fuente] = n
        print(fuente, archivo, 'filas', f.metadata.num_rows, 'tomadas', n, flush=True)

    tmp = salida + '.tmp.sqlite'
    if os.path.exists(tmp):
        os.remove(tmp)
    db = sqlite3.connect(tmp)
    db.execute('PRAGMA page_size=4096')
    db.execute('''CREATE TABLE productos(codigo TEXT PRIMARY KEY, nombre TEXT NOT NULL, marca TEXT NOT NULL,
                  cantidad TEXT NOT NULL, paises INTEGER NOT NULL, fuente INTEGER NOT NULL) WITHOUT ROWID''')
    db.execute('CREATE TABLE meta(clave TEXT PRIMARY KEY, valor TEXT NOT NULL) WITHOUT ROWID')
    db.executemany('INSERT INTO productos VALUES (?,?,?,?,?,?)', sorted(filas.values()))
    py = sum(1 for v in filas.values() if v[4] & 1)
    ar = sum(1 for v in filas.values() if v[4] & 2)
    meta = {
        'fecha_extracto': datetime.date.today().isoformat(),
        'fuente': 'Open Food Facts / Open Beauty Facts / Open Pet Food Facts — Hugging Face openfoodfacts/product-database (Parquet)',
        'licencia': 'ODbL 1.0 (base de datos); DbCL 1.0 (contenidos)',
        'total': str(len(filas)), 'paraguay': str(py), 'argentina': str(ar),
        'por_fuente': json.dumps(cont), 'version_esquema': '1',
    }
    db.executemany('INSERT INTO meta VALUES (?,?)', meta.items())
    db.commit()
    db.execute('VACUUM')
    db.close()
    os.makedirs(os.path.dirname(os.path.abspath(salida)), exist_ok=True)
    with open(tmp, 'rb') as fi, gzip.GzipFile(salida, 'wb', compresslevel=9, mtime=0) as fo:
        shutil.copyfileobj(fi, fo)
    print(json.dumps({**meta, 'sqlite_bytes': os.path.getsize(tmp), 'gz_bytes': os.path.getsize(salida)}, ensure_ascii=False, indent=1))
    os.remove(tmp)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--descargar')
    ap.add_argument('--entrada')
    ap.add_argument('--salida', default='mobile/assets/off/off_py_ar.sqlite.gz')
    a = ap.parse_args()
    if a.descargar:
        descargar(a.descargar)
    if a.entrada:
        extraer(a.entrada, a.salida)
    if not (a.descargar or a.entrada):
        ap.print_help(); sys.exit(1)
