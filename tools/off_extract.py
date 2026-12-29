#!/usr/bin/env python3
"""Contador DNIT PY — extracto local de Open Food Facts, Open Beauty Facts y Open Products Facts (Paraguay y Argentina)
para autocompletar productos sin internet.

Fuentes (exports oficiales, todas ODbL):
  · Hugging Face «openfoodfacts/product-database»: food.parquet (Open Food Facts) y petfood.parquet (Open Pet Food Facts)
    (beauty.parquet solo si no está el dump JSONL de Open Beauty Facts).
  · Dumps JSONL oficiales (desde 3.0.0-dev.25.5.3), más completos y del día:
      https://static.openbeautyfacts.org/data/openbeautyfacts-products.jsonl.gz   (higiene / cosmética)
      https://static.openproductsfacts.org/data/openproductsfacts-products.jsonl.gz (limpieza / otros)
No usa la API de búsqueda (tiene límite de frecuencia): lee los archivos completos, solo los campos necesarios.
Si un código figura en más de una fuente, gana la primera en este orden: OFF → OBF → OPFF → OPF.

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
  python3 tools/off_extract.py --descargar DIR_TMP      # baja food/petfood.parquet (~8 GB) y los JSONL de OBF/OPF
  python3 tools/off_extract.py --entrada DIR_TMP --salida mobile/assets/off/off_py_ar.sqlite.gz
  # Sin bajar los 8 GB de food.parquet: reusa las filas OFF/OPFF de un extracto anterior y suma OBF/OPF del día
  python3 tools/off_extract.py --descargar-jsonl DIR_TMP
  python3 tools/off_extract.py --entrada DIR_TMP --reusar EXTRACTO_ANTERIOR.sqlite.gz --reusar-fuentes off,opff \
      --salida mobile/assets/off/off_py_ar.sqlite.gz

Esquema versión 2 (3.0.0-dev.25.5.3): productos(codigo, nombre, marca, cantidad, paises, fuente, rubro).
  fuente 1 = OFF, 2 = OBF, 3 = OPFF, 4 = OPF (nuevo; la app lo lee como 'opf'). rubro = gran rubro orientativo
  (alcohol, bebidas, lacteos, golosinas, almacen, perfumeria, limpieza, mascotas, bazar, otros). La app lee la base
  por nombre de columna, así que lee igual la versión 1 (sin rubro) y la 2.
Filtro (desde 3.0.0-dev.25.5.3 sin ningún filtro por categoría, marca ni idioma): solo se descarta la basura real
  (código no GTIN o de relleno, sin nombre ni denominación) y lo que no es de PY/AR.
OFF sin bajar food.parquet: también acepta el export CSV oficial (en.openfoodfacts.org.products.csv.gz, ~1,6 GB) en
  DIR_TMP; combinado con --reusar, el nombre en español del extracto anterior gana y del CSV salen rubro y altas nuevas.
"""
import argparse, datetime, gzip, json, os, re, shutil, sqlite3, subprocess, sys

try:  # solo hace falta para los Parquet de Hugging Face; los JSONL de OBF/OPF se leen sin dependencias
    import pyarrow as pa
    import pyarrow.compute as pc
    import pyarrow.parquet as pq
except ImportError:  # pragma: no cover
    pa = pc = pq = None

HF = 'https://huggingface.co/datasets/openfoodfacts/product-database/resolve/main/'
ARCHIVOS = [('food.parquet', 'off'), ('beauty.parquet', 'obf'), ('petfood.parquet', 'opff')]
JSONL = [('openbeautyfacts-products.jsonl.gz', 'obf', 'https://static.openbeautyfacts.org/data/'),
         ('openproductsfacts-products.jsonl.gz', 'opf', 'https://static.openproductsfacts.org/data/')]
ORDEN = ['off', 'obf', 'opff', 'opf']
OFF_CSV = 'en.openfoodfacts.org.products.csv.gz'
FUENTE_ID = {'off': 1, 'obf': 2, 'opff': 3, 'opf': 4}
ID_FUENTE = {v: k for k, v in FUENTE_ID.items()}
COLS = ['code', 'product_name', 'generic_name', 'brands', 'quantity', 'countries_tags', 'categories_tags', 'obsolete']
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


# 3.0.0-dev.25.5.3: SIN filtro por categoría (entra todo lo de PY/AR: vinos y alcohol, almacén, lácteos, golosinas,
# higiene, limpieza, bazar, mascotas…). La categoría solo se usa para guardar un «gran rubro» orientativo por producto.
RUBROS = ['alcohol', 'bebidas', 'lacteos', 'golosinas', 'almacen', 'perfumeria', 'limpieza', 'mascotas', 'bazar', 'otros']
_ALCOHOL = ('en:alcoholic-beverages', 'en:wines', 'en:beers', 'en:spirits', 'en:liqueurs', 'en:ciders', 'en:sparkling-wines',
            'en:red-wines', 'en:white-wines', 'en:rose-wines', 'en:vodkas', 'en:whiskies', 'en:rums', 'en:gins', 'en:fernet',
            'en:aperitif', 'en:champagnes')
_LIMPIEZA_CAT = ('clean', 'detergent', 'laundry', 'dishwash', 'bleach', 'disinfect', 'softener', 'household', 'insecticide',
                 'air-freshener', 'limpieza')
_PALABRAS = {
    'alcohol': r'\b(vino|vinos|malbec|cabernet|merlot|torront[eé]s|syrah|bonarda|chardonnay|sauvignon|espumante|champa[ñn]a|cerveza|'
               r'fernet|vodka|whisky|whiskey|ron|gin|aperitivo|sidra|licor|ca[ñn]a|tequila|beer|wine)\b',
    'limpieza': r'\b(lavandina|detergente|limpiador|limpia|desinfectante|suavizante|jab[oó]n en polvo|jab[oó]n l[ií]quido para ropa|'
                r'quitamanchas|vanish|lustramuebles|desengrasante|insecticida|aromatizante|cloro|esponja|trapo|lavavajillas|multiuso)\b',
    'perfumeria': r'\b(desodorante|antitranspirante|shampoo|champ[uú]|acondicionador|crema|jab[oó]n|colonia|perfume|pasta dental|'
                  r'dent[ií]frico|cepillo dental|toallitas|pa[ñn]ales|protector solar|maquillaje|labial|afeitar|enjuague bucal)\b',
    'mascotas': r'\b(perro|perros|gato|gatos|mascota|dog|cat food|alimento balanceado)\b',
}


def rubro_de(fuente, cats, nombre):
    """Gran rubro orientativo (no filtra nada): por categorías de la fuente y, si no hay, por palabras del nombre."""
    cats = [c for c in (cats or []) if isinstance(c, str)]
    n = (nombre or '').lower()
    if fuente == 'opff' or (fuente != 'off' and any(re.search(r'(^|[:-])pets?($|-)', c) for c in cats)):
        return 'mascotas'
    if fuente == 'obf':
        return 'perfumeria'
    if any(c in _ALCOHOL or c.endswith('-wines') or c.endswith('-beers') for c in cats):
        return 'alcohol'
    if fuente == 'opf':
        if any(any(k in c for k in _LIMPIEZA_CAT) for c in cats) or re.search(_PALABRAS['limpieza'], n):
            return 'limpieza'
        if re.search(_PALABRAS['perfumeria'], n):
            return 'perfumeria'
        if re.search(_PALABRAS['mascotas'], n):
            return 'mascotas'
        return 'bazar' if cats else 'otros'
    # Open Food Facts (alimentos y bebidas; algunos productos de limpieza/higiene cargados ahí por error)
    alcohol_nombre = re.search(_PALABRAS['alcohol'], n) and not re.search(r'vinagre|levadura|sin alcohol|0[,.]0 ?%', n)
    fuerte_limp = re.search(r'\b(lavandina|detergente|suavizante|desinfectante|insecticida|quitamanchas|lavavajillas|limpiador)\b', n)
    fuerte_perf = re.search(r'\b(desodorante|antitranspirante|shampoo|pasta dental|dent[ií]frico|pa[ñn]ales|protector solar|'
                            r'enjuague bucal)\b', n)
    if cats:
        if any(c in ('en:dairies', 'en:milks', 'en:cheeses', 'en:yogurts', 'en:butters', 'en:fermented-milk-products') for c in cats):
            return 'lacteos'
        if any(c in ('en:sweet-snacks', 'en:confectioneries', 'en:chocolates', 'en:candies', 'en:chewing-gum', 'en:alfajores') for c in cats):
            return 'golosinas'
        if any(any(k in c for k in _LIMPIEZA_CAT) for c in cats) or fuerte_limp:
            return 'limpieza'
        if alcohol_nombre and not any(c in ('en:waters', 'en:sodas', 'en:juices', 'en:fruit-juices') for c in cats):
            return 'alcohol'
        if 'en:beverages' in cats or 'en:waters' in cats:
            return 'bebidas'
        return 'almacen'
    if alcohol_nombre:
        return 'alcohol'
    if fuerte_limp:
        return 'limpieza'
    if fuerte_perf:
        return 'perfumeria'
    return 'almacen'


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


# 3.0.0-dev.25.7 (--vecinos): también Brasil, Uruguay, Chile y Bolivia (bit 4), por etiqueta de país o prefijo GS1
# (Brasil 789/790, Uruguay 773, Chile 780, Bolivia 777): son productos que se venden en las fronteras de PY y AR.
VECINOS = False
TAGS_VECINOS = ('en:brazil', 'en:uruguay', 'en:chile', 'en:bolivia')
PREF_VECINOS = ('789', '790', '773', '780', '777')
_PRE_VEC = re.compile(r'0{0,2}(784|779|789|790|773|780|777)')


def paises_de(code, tags):
    tags = tags or []
    b = 0
    c = code.lstrip('0') if len(code) > 13 or (len(code) == 13 and code.startswith('0')) else code
    if 'en:paraguay' in tags or c.startswith('784'):
        b |= 1
    if 'en:argentina' in tags or c.startswith('779'):
        b |= 2
    if VECINOS and (any(t in tags for t in TAGS_VECINOS) or c.startswith(PREF_VECINOS)):
        b |= 4
    return b


def _interesa(linea):
    if 'en:paraguay' in linea or 'en:argentina' in linea:
        return True
    if VECINOS and any(t in linea for t in TAGS_VECINOS):
        return True
    return False


def descargar(dir_tmp, parquet=True):
    os.makedirs(dir_tmp, exist_ok=True)
    if parquet:
        for a, _ in ARCHIVOS:
            if a == 'beauty.parquet':
                continue  # OBF sale del dump JSONL (más completo)
            subprocess.run(['curl', '-sSL', '--retry', '3', '-o', os.path.join(dir_tmp, a), HF + a], check=True)
    for a, _, base in JSONL:
        subprocess.run(['curl', '-sSL', '--retry', '3', '-o', os.path.join(dir_tmp, a), base + a], check=True)


def nombre_jsonl(r):
    """Español si existe; si no, el principal; si no, el del idioma del producto; si no, cualquier otro idioma."""
    def txt(k):
        v = r.get(k)
        return v.strip() if isinstance(v, str) else ''
    lc = r.get('lc') or r.get('lang') or ''
    for k in ('product_name_es', 'product_name', 'product_name_%s' % lc):
        if txt(k):
            return txt(k)
    for k in sorted(r):
        if k.startswith('product_name_') and not k.endswith('_tags') and len(k) <= 17 and txt(k):
            return txt(k)
    return ''


def fila(code, nombre, brands, quantity, tags, fuente, cats=None, generico=''):
    """Filtro común: SOLO descarta basura real (código inválido o de relleno, sin nombre) y lo que no es de PY/AR.
    No filtra por categoría, marca ni idioma: sin nombre propio se usa la denominación genérica (generic_name)."""
    if not COD_OK.match(code) or not gtin_valido(code):
        return None
    p = paises_de(code, tags)
    if not p:
        return None
    nombre = limpiar(nombre, 80)
    if len(nombre) < 2:
        nombre = limpiar(generico if isinstance(generico, str) else '', 80)
    if len(nombre) < 2 or not re.search(r'[^\W\d_]', nombre):  # solo símbolos o números = basura
        return None
    marca = limpiar((brands or '').split(',')[0], 40)
    cantidad = limpiar(quantity if isinstance(quantity, str) else '', 30)
    return (code, nombre, marca, cantidad, p, FUENTE_ID[fuente], rubro_de(fuente, cats, nombre))


def leer_jsonl(ruta, fuente):
    """Dump JSONL oficial (una línea por producto). Prefiltro barato por texto antes de parsear el JSON."""
    out = {}
    with gzip.open(ruta, 'rt', encoding='utf-8', errors='replace') as f:
        for linea in f:
            if not _interesa(linea) and '784' not in linea and '779' not in linea and not (VECINOS and any(x in linea for x in PREF_VECINOS)):
                continue
            try:
                r = json.loads(linea)
            except ValueError:
                continue
            code = str(r.get('code') or '').strip()
            if r.get('obsolete') in (True, 'on', 1, '1') or code in out:
                continue
            tags = r.get('countries_tags') or []
            if not isinstance(tags, list):
                tags = []
            t = fila(code, nombre_jsonl(r), r.get('brands') if isinstance(r.get('brands'), str) else '', r.get('quantity'), tags, fuente,
                     r.get('categories_tags') if isinstance(r.get('categories_tags'), list) else [], r.get('generic_name_es') or r.get('generic_name') or '')
            if t:
                out[code] = t
    return out


def leer_off_csv(ruta):
    """Export CSV oficial de Open Food Facts (static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz,
    separado por tabuladores, una línea por producto). Devuelve {código: (fila, categorías)} de PY/AR.
    El nombre del CSV es el del idioma principal (sin product_name_es): por eso, al combinarlo con un extracto
    anterior del Parquet (nombre en español), el nombre del extracto anterior gana y del CSV se toma la categoría."""
    out = {}
    with gzip.open(ruta, 'rt', encoding='utf-8', errors='replace') as f:
        cab = f.readline().rstrip('\n').split('\t')
        ix = {k: cab.index(k) for k in ('code', 'product_name', 'generic_name', 'brands', 'quantity', 'countries_tags', 'categories_tags')}
        for linea in f:
            if not _interesa(linea) and not (_PRE_VEC if VECINOS else re.compile(r'0{0,2}(784|779)')).match(linea):
                continue
            c = linea.rstrip('\n').split('\t')
            if len(c) < len(cab):
                continue
            code = c[ix['code']].strip()
            if code in out:
                continue
            cats = [x for x in c[ix['categories_tags']].split(',') if x]
            t = fila(code, c[ix['product_name']], c[ix['brands']], c[ix['quantity']], c[ix['countries_tags']].split(','), 'off', cats,
                     c[ix['generic_name']])
            if t:
                out[code] = (t, cats)
    return out


def leer_reuso(ruta, fuentes):
    """Filas de un extracto anterior (.sqlite o .sqlite.gz) para las fuentes indicadas."""
    tmp = None
    if ruta.endswith('.gz'):
        tmp = ruta + '.reuso.tmp.sqlite'
        with gzip.open(ruta, 'rb') as fi, open(tmp, 'wb') as fo:
            shutil.copyfileobj(fi, fo)
    db = sqlite3.connect(tmp or ruta)
    ids = [FUENTE_ID[x] for x in fuentes]
    out = {}
    cols = [x[1] for x in db.execute('PRAGMA table_info(productos)')]
    sel = 'codigo,nombre,marca,cantidad,paises,fuente' + (',rubro' if 'rubro' in cols else ",''")
    for r in db.execute('SELECT %s FROM productos WHERE fuente IN (%s)' % (sel, ','.join('?' * len(ids))), ids):
        out.setdefault(ID_FUENTE[r[5]], {})[r[0]] = tuple(r)
    fecha = dict(db.execute('SELECT clave,valor FROM meta').fetchall()).get('fecha_extracto', '?')
    db.close()
    if tmp:
        os.remove(tmp)
    return out, fecha


def extraer(dir_in, salida, reusar=None, reusar_fuentes=()):
    por_fuente = {}
    reuso_fecha = None
    if reusar:
        r, reuso_fecha = leer_reuso(reusar, reusar_fuentes)
        for k, v in r.items():
            por_fuente[k] = v
            print(k, 'reusado de', reusar, '(extracto del', reuso_fecha + ')', 'filas', len(v), flush=True)
    ruta_csv = os.path.join(dir_in, OFF_CSV)
    if os.path.exists(ruta_csv):
        csv_off = leer_off_csv(ruta_csv)
        prev = por_fuente.get('off', {})
        nuevo = {}
        for code, (t, cats) in csv_off.items():
            if code in prev:  # nombre/marca del extracto anterior (español), rubro desde la categoría del CSV
                v = prev[code]
                nuevo[code] = v[:6] + (rubro_de('off', cats, v[1]),)
            else:
                nuevo[code] = t
        for code, v in prev.items():  # lo que el CSV ya no trae (borrado/fusionado) se conserva
            if code not in nuevo:
                nuevo[code] = v[:6] + (v[6] if len(v) > 6 and v[6] else rubro_de('off', [], v[1]),)
        print('off', OFF_CSV, 'del CSV', len(csv_off), 'nuevas', len(set(csv_off) - set(prev)), 'total off', len(nuevo), flush=True)
        por_fuente['off'] = nuevo
    for fu, d in list(por_fuente.items()):  # filas reusadas sin rubro (extracto viejo de 6 columnas)
        por_fuente[fu] = {k: (v[:6] + (v[6] if len(v) > 6 and v[6] else rubro_de(fu, [], v[1]),)) for k, v in d.items()}
    for archivo, fuente, _ in JSONL:
        ruta = os.path.join(dir_in, archivo)
        if fuente in por_fuente or not os.path.exists(ruta):
            continue
        por_fuente[fuente] = leer_jsonl(ruta, fuente)
        print(fuente, archivo, 'tomadas', len(por_fuente[fuente]), flush=True)
    for archivo, fuente in ARCHIVOS:
        ruta = os.path.join(dir_in, archivo)
        if fuente in por_fuente:
            continue
        if not os.path.exists(ruta):
            print('falta', ruta, '(se omite)')
            continue
        if pq is None:
            sys.exit('falta pyarrow (pip install pyarrow) para leer ' + ruta)
        por_fuente[fuente] = {}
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
                if r.get('obsolete') or code in por_fuente[fuente]:
                    continue
                tf = fila(code, nombre_de(r['product_name']), r['brands'], r['quantity'], r['countries_tags'], fuente,
                          r.get('categories_tags'), nombre_de(r.get('generic_name')) if isinstance(r.get('generic_name'), list) else (r.get('generic_name') or ''))
                if tf:
                    por_fuente[fuente][code] = tf
                    n += 1
        print(fuente, archivo, 'filas', f.metadata.num_rows, 'tomadas', n, flush=True)

    # unión con prioridad OFF → OBF → OPFF → OPF
    filas = {}
    cont = {}
    for fu in ORDEN:
        n = 0
        for code, t in sorted(por_fuente.get(fu, {}).items()):
            if code not in filas:
                filas[code] = t
                n += 1
        cont[fu] = n
    # un código que está en OFF y también en OBF/OPF/OPFF: datos de OFF, rubro de la base especializada
    for fu in ('obf', 'opff', 'opf'):
        for code, t in por_fuente.get(fu, {}).items():
            if code in filas and filas[code][5] == FUENTE_ID['off'] and t[6] not in ('otros', 'bazar'):
                filas[code] = filas[code][:6] + (t[6],)

    tmp = salida + '.tmp.sqlite'
    if os.path.exists(tmp):
        os.remove(tmp)
    db = sqlite3.connect(tmp)
    db.execute('PRAGMA page_size=4096')
    db.execute('''CREATE TABLE productos(codigo TEXT PRIMARY KEY, nombre TEXT NOT NULL, marca TEXT NOT NULL,
                  cantidad TEXT NOT NULL, paises INTEGER NOT NULL, fuente INTEGER NOT NULL,
                  rubro TEXT NOT NULL DEFAULT '') WITHOUT ROWID''')
    db.execute('CREATE TABLE meta(clave TEXT PRIMARY KEY, valor TEXT NOT NULL) WITHOUT ROWID')
    db.executemany('INSERT INTO productos VALUES (?,?,?,?,?,?,?)', sorted(filas.values()))
    py = sum(1 for v in filas.values() if v[4] & 1)
    ar = sum(1 for v in filas.values() if v[4] & 2)
    meta = {
        'fecha_extracto': datetime.date.today().isoformat(),
        'fuente': 'Open Food Facts / Open Beauty Facts / Open Pet Food Facts / Open Products Facts — Hugging Face openfoodfacts/product-database (Parquet) y dumps JSONL oficiales de static.openbeautyfacts.org / static.openproductsfacts.org',
        'licencia': 'ODbL 1.0 (base de datos); DbCL 1.0 (contenidos)',
        'total': str(len(filas)), 'paraguay': str(py), 'argentina': str(ar),
        'por_fuente': json.dumps(cont), 'version_esquema': '2',
        'por_rubro': json.dumps({r: sum(1 for v in filas.values() if v[6] == r) for r in RUBROS}),
        'filtro': 'sin filtro por categoria; solo PY/AR' + (' + vecinos BR/UY/CL/BO (bit 4)' if VECINOS else '') + ', GTIN valido, con nombre (o denominacion generica)',
        'vecinos': str(sum(1 for v in filas.values() if v[4] & 4)),
    }
    if reuso_fecha:
        meta['reusado'] = json.dumps({'fuentes': list(reusar_fuentes), 'fecha_extracto_anterior': reuso_fecha})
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
    ap.add_argument('--descargar-jsonl')
    ap.add_argument('--entrada')
    ap.add_argument('--reusar', help='extracto anterior (.sqlite o .sqlite.gz) del que se toman las filas de --reusar-fuentes')
    ap.add_argument('--reusar-fuentes', default='off,opff')
    ap.add_argument('--salida', default='mobile/assets/off/off_py_ar.sqlite.gz')
    ap.add_argument('--vecinos', action='store_true', help='sumar Brasil, Uruguay, Chile y Bolivia (bit 4 de paises)')
    a = ap.parse_args()
    VECINOS = a.vecinos
    if a.descargar:
        descargar(a.descargar)
    if a.descargar_jsonl:
        descargar(a.descargar_jsonl, parquet=False)
    if a.entrada:
        extraer(a.entrada, a.salida, a.reusar, [x for x in a.reusar_fuentes.split(',') if x] if a.reusar else ())
    if not (a.descargar or a.descargar_jsonl or a.entrada):
        ap.print_help(); sys.exit(1)
