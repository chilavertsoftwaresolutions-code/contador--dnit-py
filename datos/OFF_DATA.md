# Datos de productos: Open Food Facts (licencia ODbL)

Contador DNIT PY incluye una **base local de productos de Paraguay y Argentina** derivada de
[Open Food Facts](https://world.openfoodfacts.org/) (y de sus proyectos hermanos Open Beauty Facts y Open Pet Food
Facts), que se usa para **proponer nombre, marca y presentación** al dar de alta un código de barras que no está en el
catálogo. El precio nunca sale de esta base: lo carga el comercio.

**Atribución:** Datos de productos: Open Food Facts, licencia ODbL. © colaboradores de Open Food Facts.

## Licencia

- La base de datos de Open Food Facts está disponible bajo la
  [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/); los contenidos de cada registro,
  bajo la [Database Contents License (DbCL) 1.0](https://opendatacommons.org/licenses/dbcl/1-0/).
- El extracto incluido en la app (`mobile/assets/off/off_py_ar.sqlite.gz`) es una **base de datos derivada** y se
  distribuye **bajo la misma licencia ODbL 1.0**. Se publica junto con este archivo y con el script que lo genera
  (`tools/off_extract.py`), en el repositorio público de la app (carpeta `datos/`).
- Las imágenes de Open Food Facts (otra licencia, CC BY-SA) **no** se incluyen.

## Extracto incluido en 3.0.0-dev.25.5

| Dato | Valor |
|---|---|
| Fecha del extracto | 2026-12-28 |
| Fuente | Export Parquet oficial en Hugging Face, dataset `openfoodfacts/product-database` (`food.parquet`, `beauty.parquet`, `petfood.parquet`), descargado el 2026-12-28 |
| Filtro | No obsoleto · código GTIN válido (8/12/13/14 dígitos con dígito de control correcto) · con nombre · `countries_tags` contiene `en:paraguay` o `en:argentina`, **o** el código empieza con 784 (GS1 Paraguay) o 779 (GS1 Argentina) |
| Campos | código, nombre (español si existe; si no, el principal), marca (la primera), cantidad/presentación, países (bit 1 = PY, bit 2 = AR), fuente (1 = OFF, 2 = Beauty, 3 = Pet Food). Sin imágenes ni ningún otro dato |
| Productos | **25.610** en total: **2.482 de Paraguay** y **23.638 de Argentina** (510 figuran en ambos) |
| Por fuente | Open Food Facts 25.170 · Open Beauty Facts 414 · Open Pet Food Facts 26 |
| Tamaño | SQLite 1.355.776 bytes → comprimido con gzip -9: **552.167 bytes** (asset del APK) |

Open Products Facts no publica un export Parquet en ese dataset; sus productos se consultan solo en línea.

## Cómo regenerarlo

```bash
pip install pyarrow
python3 tools/off_extract.py --descargar /tmp/off          # ~8 GB (food.parquet es el grande)
python3 tools/off_extract.py --entrada /tmp/off --salida mobile/assets/off/off_py_ar.sqlite.gz
```

El script imprime fecha, conteos y tamaños, y los guarda también en la tabla `meta` del SQLite. No usa la API de
búsqueda de Open Food Facts (tiene límite de frecuencia).

## Uso en la app

Orden de búsqueda al escanear o tipear un código que no existe: **catálogo propio → base local incluida (sin internet)
→ consulta en internet** (API v3 de Open Food Facts → Open Products Facts → Open Beauty Facts; solo con el ajuste
«Buscar datos de productos en internet (Open Food Facts)» encendido y con conexión; se envía solo el código) **→ carga
manual**. Los datos propuestos se muestran con el aviso «Datos de Open Food Facts (ODbL), revisalos» y el usuario los
confirma al guardar. La atribución está en Ajustes › Acerca de.

Si encontrás un dato incorrecto, se corrige en el propio Open Food Facts (openfoodfacts.org), que es una base
colaborativa.
