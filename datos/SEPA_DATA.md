# Catálogo SEPA de Argentina (Contador PY 3.0.0-dev.25.6)

**Fuente:** SEPA – Sistema Electrónico de Publicidad de Precios Argentinos, Secretaría de Comercio de la Nación.
Datos abiertos: https://datos.produccion.gob.ar/dataset/sepa-precios
**Licencia:** Creative Commons Atribución 4.0 Internacional (CC BY 4.0). Se cita la fuente en la app
(Ajustes › Acerca de › «Precios de referencia de Argentina: SEPA…») y en el aviso del alta de producto.

## Qué se incluye

- Archivo usado: `sepa_lunes.zip` publicado el 2026-12-28 (precios del 28/12/2026), 13 cadenas, 13.298.487 filas de
  precios por sucursal.
- Catálogo único por EAN (GTIN-8/12/13 con dígito de control válido, marcado como EAN por la cadena; sin códigos
  internos ni de balanza): descripción (la más completa entre las frecuentes), marca, presentación (sacada de la
  descripción), rubro por palabras clave y **precio de referencia = mediana nacional del precio de lista** entre todas
  las sucursales que lo informan, con la fecha del archivo.
- Asset: `mobile/assets/sepa/sepa_ar.sqlite.gz` (tablas `productos` y `meta`).

## Cómo se usa en la app

- Solo con el país **Argentina** ($). Al dar de alta un código nuevo, si está en el catálogo, se precargan nombre,
  marca, presentación y el precio; el aviso dice «precio de referencia SEPA dd/mm/aaaa (mediana nacional)». El
  comerciante lo cambia si no corresponde. En Paraguay no se usa.
- Es una foto: los precios no se actualizan solos (más adelante: botón para actualizar referencias online).

## Cómo regenerarlo

```
python3 tools/sepa_extract.py sepa_<dia>.zip sepa_ar.sqlite AAAA-MM-DD
gzip -9 -c sepa_ar.sqlite > mobile/assets/sepa/sepa_ar.sqlite.gz
```
