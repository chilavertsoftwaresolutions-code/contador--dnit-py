# Datos de productos: Open Food Facts, Open Beauty Facts y Open Products Facts (licencia ODbL)

Contador DNIT PY incluye una **base local de productos de Paraguay y Argentina** derivada de
[Open Food Facts](https://world.openfoodfacts.org/) y de sus proyectos hermanos
[Open Beauty Facts](https://world.openbeautyfacts.org/) (higiene y cosmética),
[Open Products Facts](https://world.openproductsfacts.org/) (limpieza, bazar y otros) y Open Pet Food Facts, que se usa para **proponer nombre, marca y presentación** al dar de alta un código de barras que no está en el
catálogo. El precio nunca sale de esta base: lo carga el comercio.

**Atribución:** Datos de productos: Open Food Facts, Open Beauty Facts y Open Products Facts, licencia ODbL.
© colaboradores de Open Food Facts, Open Beauty Facts y Open Products Facts.

## Licencia

- Las bases de Open Food Facts, Open Beauty Facts, Open Products Facts y Open Pet Food Facts están disponibles bajo la
  [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/); los contenidos de cada registro,
  bajo la [Database Contents License (DbCL) 1.0](https://opendatacommons.org/licenses/dbcl/1-0/).
- El extracto incluido en la app (`mobile/assets/off/off_py_ar.sqlite.gz`) es una **base de datos derivada** y se
  distribuye **bajo la misma licencia ODbL 1.0**. Se publica junto con este archivo y con el script que lo genera
  (`tools/off_extract.py`), en el repositorio público de la app (carpeta `datos/`).
- Las imágenes de Open Food Facts (otra licencia, CC BY-SA) **no** se incluyen.

## Extracto incluido en 3.0.0-dev.25.7

| Dato | Valor |
|---|---|
| Fecha del extracto | 2026-12-29 |
| Fuentes | Las mismas de 3.0.0-dev.25.5.3 (filas OFF/OPFF reutilizadas del extracto del 2026-12-28) + export CSV oficial `en.openfoodfacts.org.products.csv.gz` y dumps JSONL oficiales de Open Beauty Facts y Open Products Facts bajados el 2026-12-29 |
| Filtro | Igual que antes (sin filtro por categoría; solo GTIN válido y con nombre) pero ahora también entran los productos etiquetados en **Brasil, Uruguay, Chile y Bolivia** (bit 4 en `paises`), muy vendidos en comercios de frontera |
| Totales | 90.001 productos: Paraguay 2.547 · Argentina 24.136 · vecinos 63.980. Por fuente: OFF 87.883 · OBF 1.162 · OPF 930 · OPFF 26 |
| Tamaño | SQLite 5.783.552 B · gz 2.100.966 B · esquema versión 2 (sin cambios) |

## Extracto incluido en 3.0.0-dev.25.5.3

| Dato | Valor |
|---|---|
| Fecha del extracto | 2026-12-28 |
| Fuentes | Open Food Facts: filas del extracto de dev.25.5 (Parquet oficial de Hugging Face `openfoodfacts/product-database`, `food.parquet`, nombre en español) **+** export CSV oficial `en.openfoodfacts.org.products.csv.gz` del 2026-12-28 (altas nuevas y categoría). Open Beauty Facts: dump JSONL oficial `openbeautyfacts-products.jsonl.gz` del 2026-12-28. Open Products Facts: dump JSONL oficial `openproductsfacts-products.jsonl.gz` del 2026-12-28 (no publica Parquet en Hugging Face). Open Pet Food Facts: filas del extracto de dev.25.5 (`petfood.parquet`) |
| Filtro | **Sin filtro por categoría, marca ni idioma** (entran vinos y bebidas alcohólicas, almacén, lácteos, golosinas, higiene, limpieza, bazar, mascotas…). Solo se descarta basura real: código que no es GTIN válido (8/12/13/14 dígitos con dígito de control correcto, no todo ceros), producto sin nombre en ningún idioma ni denominación genérica, obsoleto. Y lo que no es de PY/AR: `countries_tags` contiene `en:paraguay` o `en:argentina`, **o** el código empieza con 784 (GS1 Paraguay) o 779 (GS1 Argentina) |
| Campos | código, nombre (español si existe; si no, el principal; si no, cualquier idioma; si no, la denominación genérica), marca (la primera), cantidad/presentación, países (bit 1 = PY, bit 2 = AR), fuente (1 = OFF, 2 = Beauty, 3 = Pet Food, 4 = Products), **rubro** (gran rubro orientativo, nuevo). Sin imágenes ni ningún otro dato |
| Esquema | versión 2: `productos(codigo, nombre, marca, cantidad, paises, fuente, rubro)`. La app lee por nombre de columna (lee también la versión 1, sin `rubro`) |
| Productos | **26.130** en total: **2.534 de Paraguay** y **24.133 de Argentina** (los que figuran en ambos cuentan en los dos) |
| Por fuente | Open Food Facts 25.555 · Open Beauty Facts 408 · Open Products Facts 141 · Open Pet Food Facts 26 (si un código está en varias, gana OFF → OBF → OPFF → OPF; OBF trae 487 y OPF 174 antes de quitar repetidos) |
| Por gran rubro | almacén 21.476 · golosinas 1.754 · lácteos 1.079 · bebidas sin alcohol 815 · perfumería/higiene 501 · vinos y bebidas alcohólicas 319 · limpieza 47 · mascotas 27 · bazar 30 · otros 82 |
| Tamaño | SQLite 1.601.536 bytes → gzip -9: **588.008 bytes** (asset del APK) |

El rubro sale de las categorías de cada base y, si el producto no tiene categoría (16.465 de los de OFF de PY/AR no
tienen), de palabras del nombre; es orientativo y **no** filtra nada. En el CSV de OFF del 2026-12-28 hay 28.976
productos de PY/AR: 25.082 pasan, 409 tienen código inválido y 3.485 no tienen nombre ni denominación (basura).

## Cómo regenerarlo

```bash
pip install pyarrow
python3 tools/off_extract.py --descargar /tmp/off          # ~8 GB (food.parquet es el grande) + JSONL de OBF/OPF
python3 tools/off_extract.py --entrada /tmp/off --salida mobile/assets/off/off_py_ar.sqlite.gz
```

Así se generó el de dev.25.5.3 (sin volver a bajar los 8 GB de `food.parquet`):

```bash
cd /tmp/off
curl -sSLO https://static.openfoodfacts.org/data/en.openfoodfacts.org.products.csv.gz       # ~1,6 GB
curl -sSLO https://static.openbeautyfacts.org/data/openbeautyfacts-products.jsonl.gz       # ~110 MB
curl -sSLO https://static.openproductsfacts.org/data/openproductsfacts-products.jsonl.gz   # ~40 MB
python3 tools/off_extract.py --entrada /tmp/off --reusar EXTRACTO_DEV25_5.sqlite.gz --reusar-fuentes off,opff \
    --salida mobile/assets/off/off_py_ar.sqlite.gz
```

El script imprime fecha, conteos y tamaños, y los guarda también en la tabla `meta` del SQLite. No usa la API de
búsqueda de Open Food Facts (tiene límite de frecuencia).

## Uso en la app

Orden de búsqueda al escanear o tipear un código que no existe: **catálogo propio → base local incluida (sin internet)
→ consulta en internet** (API v3 de Open Food Facts → Open Beauty Facts → Open Products Facts, en ese orden desde
dev.25.5.3, con cache de 7 días también de las respuestas negativas, por fuente; solo con el ajuste
«Buscar datos de productos en internet (Open Food Facts)» encendido y con conexión; se envía solo el código) **→ carga
manual**. Los datos propuestos se muestran con el aviso «Datos de Open Food Facts (ODbL), revisalos» (o «…de Open Beauty Facts…» /
«…de Open Products Facts…», según la base de donde salieron) y el usuario los
confirma al guardar. La atribución está en Ajustes › Acerca de.

Si encontrás un dato incorrecto, se corrige en la propia base (openfoodfacts.org, openbeautyfacts.org u
openproductsfacts.org), que son colaborativas.
