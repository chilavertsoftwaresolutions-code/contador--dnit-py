#!/usr/bin/env python3
"""Catálogo SEPA de Argentina para Contador PY (3.0.0-dev.25.6).

Fuente: SEPA - Sistema Electrónico de Publicidad de Precios Argentinos, Secretaría de Comercio de la Nación,
https://datos.produccion.gob.ar/dataset/sepa-precios — licencia Creative Commons Atribución 4.0 (CC BY 4.0).

Lee UN archivo diario (ZIP con un ZIP por cadena, cada uno con productos.csv separado por «|») y arma un catálogo
único por EAN: descripción (la más frecuente), marca, presentación (sacada de la descripción), rubro por palabras
clave y precio de referencia = MEDIANA NACIONAL del precio de lista entre todas las sucursales que lo informan, con
la fecha del archivo. Solo códigos GTIN válidos (8, 12 o 13 dígitos con dígito de control correcto, marcados como
EAN por la cadena); sin códigos internos ni de balanza (prefijo 2).

Uso: sepa_extract.py <sepa_dia.zip> <salida.sqlite> [AAAA-MM-DD]
Salida: tabla productos(codigo TEXT PRIMARY KEY, nombre, marca, cantidad, rubro, precio INTEGER, n INTEGER)
        y meta(clave, valor): fecha, fuente, licencia, filas, cadenas.
"""
import array
import collections
import io
import re
import sqlite3
import statistics
import sys
import zipfile

RUBROS = [
    ('almacén', r'\b(YERBA|AZUCAR|ARROZ|FIDEOS|HARINA|ACEITE|TE EN SAQUITOS|CAFE)\b'),
    ('limpieza', r'\b(LAVANDINA|DETERG|LIMPIADOR|DESINFECT|JABON (EN )?POLVO|JABON LIQ(UIDO)? (PARA )?ROPA|SUAVIZANTE|QUITAMANCHAS|'
                 r'LIMPIA ?VIDRIO|CERA |ESPONJA|TRAPO|REJILLA|BOLSAS? (DE )?RESIDUO|INSECTICIDA|AROMATIZ|DESODORANTE DE AMBIENTE|'
                 r'LUSTRAMUEBLE|ANTIGRASA|DESTAPA|PAPEL HIGIEN|ROLLO DE COCINA|SERVILLETA|CLORO|AMONIACO|ALCOHOL EN GEL|ALCOHOL ETILICO)'),
    ('perfumería', r'\b(SHAMPOO|ACONDICIONADOR|DESODORANTE|ANTITRANSP|JABON (DE )?TOCADOR|CREMA (DE )?(MANOS|CORPORAL|FACIAL|DENTAL)|'
                   r'PASTA DENTAL|CEPILLO DENTAL|ENJUAGUE BUCAL|PERFUME|COLONIA|FRAGANCIA|TOALLITAS?|PROTECTOR(ES)? DIARIO|'
                   r'PANAL|PAÑAL|AFEITADORA|MAQUINA DE AFEITAR|ESPUMA DE AFEITAR|TINTURA|COLORACION|MAQUILLAJE|LABIAL|ESMALTE|'
                   r'PROTECTOR SOLAR|BRONCEADOR|GEL (PARA )?(CABELLO|PELO)|ALGODON|HISOPOS)'),
    ('vinos y alcohol', r'\b(VINO|ESPUMANTE|CHAMPAGNE|SIDRA|CERVEZA|FERNET|WHISKY|VODKA|GIN|RON |APERITIVO|LICOR|VERMOUTH|VERMUT|'
                        r'MALBEC|CABERNET|TORRONTES|CHARDONNAY|MERLOT|BONARDA|SYRAH|SAUVIGNON|TINTO|ROSADO|CAÑA|GRAPPA|TEQUILA)'),
    ('bebidas', r'\b(GASEOSA|AGUA (MINERAL|SABORIZADA|CON GAS|SIN GAS)|AGUA\b|JUGO|ISOTONIC|ENERGIZANTE|SODA|POMELO|COLA|7UP|SPRITE|'
                r'FANTA|PEPSI|COCA|SCHWEPPES|TONICA|AMARGO)'),
    ('lácteos', r'\b(LECHE|YOGUR|YOGHURT|QUESO|MANTECA|CREMA DE LECHE|DULCE DE LECHE|POSTRE|RICOTA|LACTEO|MUZZARELLA|MOZZARELLA|CREMOSO)'),
    ('golosinas', r'\b(ALFAJOR|CHOCOLATE|CARAMELO|CHICLE|GOMITAS?|GALLETITAS?|GALLETAS?|TURRON|BOMBON|OBLEA|CHUPETIN|PASTILLAS|'
                  r'BARRA DE CEREAL|CONFITE|MANI)'),
    ('bazar', r'\b(VASO|PLATO|TAZA|CUBIERTO|CUCHILLO|TENEDOR|CUCHARA|OLLA|SARTEN|BOWL|JARRA|TERMO|MATE\b|BOMBILLA|ENCENDEDOR|FOSFOROS|'
              r'VELA|PILA|PILAS|LAMPARA|FOCO|ALUMINIO|FILM|PAPEL MANTECA|BOLSA HERMETICA|TUPPER|RECIPIENTE|ESCOBA|BALDE|SECADOR|'
              r'PALITA|GUANTES|BROCHE|CANASTO|PERCHA|CINTA|PEGAMENTO|CUADERNO|LAPICERA|GLOBO|COTILLON|DESCARTABLE)'),
    ('mascotas', r'\b(PERRO|GATO|MASCOTA|PEDIGREE|WHISKAS|DOG CHOW|CAT CHOW|EXCELLENT|PIEDRAS SANITARIAS|ALIMENTO BALANCEADO)'),
    ('almacén', r'.'),
]
_RUBROS = [(r, re.compile(p)) for r, p in RUBROS]
_PRES = re.compile(r'(?:\bX\s*)?(\d+(?:[.,]\d+)?)\s*(KG|KGS|GR|GRS|G|MG|L|LT|LTS|LITROS?|ML|CC|CM3|M|MTS|U|UN|UNID(?:ADES)?)\b')


def rubro_de(desc: str) -> str:
    for r, p in _RUBROS:
        if p.search(desc):
            return r
    return 'almacén'


def gtin_ok(c: str) -> bool:
    if not c.isdigit() or len(c) not in (8, 12, 13):
        return False
    if c.startswith('2') or set(c) == {'0'}:
        return False
    d = [int(x) for x in c]
    s = sum(x * (3 if i % 2 == 0 else 1) for i, x in enumerate(reversed(d[:-1])))
    return (10 - s % 10) % 10 == d[-1]


def presentacion(desc: str) -> str:
    m = list(_PRES.finditer(desc))
    if not m:
        return ''
    n, u = m[-1].group(1).replace(',', '.'), m[-1].group(2)
    u = {'KGS': 'kg', 'KG': 'kg', 'GRS': 'g', 'GR': 'g', 'G': 'g', 'MG': 'mg', 'L': 'l', 'LT': 'l', 'LTS': 'l', 'LITRO': 'l', 'LITROS': 'l',
         'ML': 'ml', 'CC': 'ml', 'CM3': 'ml', 'M': 'm', 'MTS': 'm', 'U': 'u', 'UN': 'u', 'UNID': 'u', 'UNIDADES': 'u'}.get(u, u.lower())
    if n.endswith('.0'):
        n = n[:-2]
    return f"{n.replace('.', ',')} {u}"


_COLA = re.compile(r'\s+[A-Z]{2,4}-\d+(?:[.,]\d+)?-[A-Za-z]+\.?$')


def limpiar(s: str, maxlen: int) -> str:
    s = re.sub(r'\s+', ' ', (s or '').replace('\ufeff', '')).strip()
    s = _COLA.sub('', s).strip()  # «… PVC-1000-ml.» que agrega una cadena
    return s[:maxlen].strip()


def main():
    src, out = sys.argv[1], sys.argv[2]
    fecha = sys.argv[3] if len(sys.argv) > 3 else ''
    precios: dict[str, array.array] = {}
    descs: dict[str, collections.Counter] = {}
    marcas: dict[str, collections.Counter] = {}
    filas = 0
    cadenas = 0
    z = zipfile.ZipFile(src)
    for n in z.namelist():
        if not n.endswith('.zip'):
            continue
        if not fecha:
            m = re.search(r'(\d{4}-\d{2}-\d{2})', n)
            fecha = m.group(1) if m else ''
        zi = zipfile.ZipFile(io.BytesIO(z.read(n)))
        pf = [x for x in zi.namelist() if x.endswith('productos.csv')]
        if not pf:
            continue
        cadenas += 1
        with zi.open(pf[0]) as f:
            t = io.TextIOWrapper(f, encoding='utf-8', errors='replace')
            cab = t.readline().replace('\ufeff', '').strip().split('|')
            ix = {k: i for i, k in enumerate(cab)}
            i_cod, i_ean, i_desc, i_marca, i_precio = (ix['id_producto'], ix['productos_ean'], ix['productos_descripcion'],
                                                      ix['productos_marca'], ix['productos_precio_lista'])
            for linea in t:
                p = linea.rstrip('\n').split('|')
                if len(p) <= i_precio or p[i_ean].strip() != '1':
                    continue
                c = p[i_cod].strip()
                if len(c) == 13 and c.startswith('00000'):
                    c = c[5:]  # EAN-8 completado con ceros
                elif len(c) == 13 and c.startswith('0') and gtin_ok(c[1:]) and not gtin_ok(c):
                    c = c[1:]
                if not gtin_ok(c):
                    continue
                try:
                    pr = float(p[i_precio])
                except ValueError:
                    continue
                if not (0 < pr < 50_000_000):
                    continue
                filas += 1
                a = precios.get(c)
                if a is None:
                    a = precios[c] = array.array('f')
                    descs[c] = collections.Counter()
                    marcas[c] = collections.Counter()
                a.append(pr)
                d = limpiar(p[i_desc], 80)
                if d and (len(descs[c]) < 6 or d in descs[c]):
                    descs[c][d] += 1
                mk = limpiar(p[i_marca], 40)
                if mk and mk not in ('-', 'SIN MARCA', 'S/M', 'GENERICO') and (len(marcas[c]) < 4 or mk in marcas[c]):
                    marcas[c][mk] += 1
        print(f'{n}: acumulado {filas} filas, {len(precios)} EAN', flush=True)
    db = sqlite3.connect(out)
    db.execute('DROP TABLE IF EXISTS productos')
    db.execute('DROP TABLE IF EXISTS meta')
    db.execute('CREATE TABLE productos(codigo TEXT PRIMARY KEY, nombre TEXT, marca TEXT, cantidad TEXT, rubro TEXT, precio INTEGER, n INTEGER) WITHOUT ROWID')
    db.execute('CREATE TABLE meta(clave TEXT PRIMARY KEY, valor TEXT)')
    por_rubro = collections.Counter()
    filas_out = []
    for c, a in precios.items():
        if not descs[c]:
            continue
        # la descripción más completa entre las frecuentes (algunas cadenas cortan a 20 caracteres)
        top = descs[c].most_common()
        tope = max(1, top[0][1] // 5)
        nombre = max((d for d, k in top if k >= tope), key=len)
        if len(nombre) < 3:
            continue
        marca = marcas[c].most_common(1)[0][0] if marcas[c] else ''
        med = int(round(statistics.median(a)))
        r = rubro_de(' '.join(d for d, _ in top).upper())  # todas las descripciones (algunas abrevian)
        por_rubro[r] += 1
        filas_out.append((c, nombre, marca, presentacion(nombre.upper()), r, med, len(a)))
    db.executemany('INSERT INTO productos VALUES (?,?,?,?,?,?,?)', filas_out)
    for k, v in {'fecha': fecha, 'fuente': 'SEPA - Secretaría de Comercio de la Nación (datos.produccion.gob.ar/dataset/sepa-precios)',
                 'licencia': 'CC BY 4.0', 'filas': str(filas), 'cadenas': str(cadenas), 'productos': str(len(filas_out))}.items():
        db.execute('INSERT INTO meta VALUES (?,?)', (k, v))
    db.commit()
    db.execute('VACUUM')
    db.close()
    print('productos', len(filas_out), 'filas', filas, 'cadenas', cadenas, 'fecha', fecha)
    print('por rubro', dict(por_rubro.most_common()))


if __name__ == '__main__':
    main()
