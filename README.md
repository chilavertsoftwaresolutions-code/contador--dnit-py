# Contador DNIT PY

App Android para contribuyentes y estudios contables de Paraguay: lee KuDE y QR de facturas electrónicas, arma los libros de compras y ventas, proyecta el IVA prepara la **facturación electrónica SIFEN en modo prueba** y ahora suma **impuestos y contabilidad** (IVA, IRE, IRP, libro diario y balance).

## Descargar

[Descargar Contador DNIT PY para Android (APK)](https://github.com/chilavertsoftwaresolutions-code/contador--dnit-py/raw/main/contador_dnit_py.apk)

También disponible en [Releases](https://github.com/chilavertsoftwaresolutions-code/contador--dnit-py/releases).

Versión actual: 3.0.0-dev.25.19 (versión de desarrollo) · Requiere Android 7.0 o superior · arm64.

## Novedades de 3.0.0-dev.25.19

- **Logo y sello desde CobraStats**: «Importar desde CobraStats» ahora también carga el **logo de la empresa** y el **sello del cobrador** que vienen en el paquete, en los mismos lugares que la carga manual (Config › Empresa y recibos › Logo / Firma y sello). El **pagaré** lleva el logo en el encabezado y el **recibo** el logo arriba y el sello en «Firma y sello» del que recibe. Si ya había un logo o sello cargado, no se reemplaza.
- **Límite de interés** (Config › Mora y cobranza), como en CobraStats: interruptor «Aplicar límite de interés», promedio BCP anual, tasa máxima mensual y anual. Prendido: no se puede guardar un **préstamo nuevo** con una tasa mayor a la máxima (con un mensaje claro). Apagado: solo se avisa. Los préstamos existentes no cambian. El importador toma estos campos de CobraStats si vienen con valor.
- Sin permisos nuevos. Sin cambios en etiquetas ni en la impresión de tickets.

## Novedades de 3.0.0-dev.25.18

- **Multi-caja sin Servicios de Google Play** (por ejemplo POS Sunmi V2s): la caja puede entrar a Google por el **navegador** del aparato (OAuth con PKCE, sin datos secretos en la app). La cuenta y el acceso quedan guardados cifrados en el aparato y se renuevan solos.
- **Forma de entrar con respaldo automático**: en **Automática**, si el aparato tiene Google Play entra por Google directo como siempre; si no lo tiene, si da error o no responde, pasa sola al navegador. Se recuerda en cada aparato la forma que funcionó.
- Nuevo selector en Multi-caja: **«Forma de entrar: Automática / Google directo / Navegador»**.
- La revisión de la cuenta del negocio y «Cambiar cuenta de Google» funcionan igual por el navegador. La sincronización automática nunca abre el navegador ni muestra carteles.

## Novedades de 3.0.0-dev.25.17

- **Multi-caja, cuenta correcta**: antes de sincronizar, cada caja compara la cuenta de Google con la que entró con la del negocio. Si es otra, no sincroniza y muestra «Este aparato entró con X; el negocio usa Y» con el botón **«Cambiar cuenta de Google»**. La pantalla muestra siempre la cuenta del negocio y la de este aparato.
- **«Actualizar datos»** siempre muestra un resultado claro (también «Sin novedades») y los errores en palabras simples (sin internet, sin Servicios de Google Play).
- **Precios en todas las cajas**: al guardar un precio se envía enseguida; las demás cajas vinculadas lo toman solas cada 2 minutos con la app abierta. Botón **«Enviar precios a todas las cajas»** y opción para apagar la actualización automática. Los precios que llegan cambiados se suman a la cola de etiquetas de góndola.
- La actualización automática **no muestra carteles**: solo un ícono chico en la barra de la caja (gira al actualizar, punto rojo si hay un problema, número con los precios nuevos). Tocándolo se abre Multi-caja.

## Novedades de 3.0.0-dev.25.16

- **Modo góndola**: el código leído (lector de la Sunmi, cámara o tipeado) se busca con la misma función que la caja: encuentra el mismo producto y precio, ofrece copiar los de otro rubro, abre el alta rápida con los datos de la base de referencia precargados si el producto no está, y reconoce UPC ⇄ EAN-13 con 0 adelante.
- **Flujo continuo**: leer → confirmar el precio (Enter u «OK») → sale la etiqueta → la pantalla queda sola en «Listo para escanear» con el foco en el campo de lectura.
- Opción **«Imprimir sin confirmar si el precio no cambió»** y **cola de etiquetas** cuando no hay impresora térmica (o no imprimió), para imprimirlas después.

## Novedades de 3.0.0-dev.25.15

- **Cajón de dinero**: ajuste para elegir el pin del conector (pin 2 o pin 5) y botón **«Detectar cajón»**, que consulta el estado de la impresora y prueba el pin 2 y después el 5. Si la impresora no devuelve su estado, se elige a mano con «Probar pin 2 / pin 5». Toda apertura sin venta (detectar, probar, abrir) queda registrada en Seguridad de la caja. En Sunmi de mostrador se usa el cajón de la impresora interna; en las de mano (sin conector) no aparece.
- **Multi-caja**: el lector de la app ahora acepta el QR de vinculación a la primera (marco cuadrado «Escanear QR»); el QR del dueño es más grande y sube el brillo de la pantalla. Alternativa sin cámara: **código corto** para escribir y botón **«Compartir código por WhatsApp»** (es PRIVADO: da acceso a los datos del negocio); también se acepta pegando el texto completo. Si la cuenta de Google todavía no está autorizada, la app lo dice claro.
- **Datos por rubro**: si hay cajas abiertas, «Separar» (y «Volver a datos juntos») avisa cuáles cerrar **antes** de pedir la confirmación.
- **Lavandería**: en el aviso masivo la lista de órdenes se actualiza entre un aviso y otro.
- Más pruebas automáticas (informe de cobertura en COBERTURA_DEV25_15.md del código).

## Novedades de 3.0.0-dev.25.14

- **Datos por rubro**: cada rubro puede tener su propia caja (apertura, retiros, arqueo y cierre), sus ajustes y su numeración (T-LA-000001…). Antes de separar se guarda una copia de seguridad automática y se puede volver atrás sin perder nada.
- **Resumen del dueño** con las ventas de todos los rubros juntos (solo lectura) y **permisos de empleado por rubro**.
- **Exportar / importar** clientes y precios de cada rubro en CSV (Excel).
- **Lavandería**: «Lista para retirar» de un toque (cambia el estado y abre el WhatsApp del cliente), aviso masivo y recordatorio sugerido.
- **Escanear QR** desde la barra de cualquier pantalla de un rubro: abre el ticket, recibo, orden o cupón.
- **Ticket nuevo** «Comprobante interno de venta» (térmico y PDF): número interno, fecha, cajero, columnas, total destacado y la leyenda «no válido como factura». Nombre del negocio por rubro.
- **Correcciones**: fiado que se mezclaba entre rubros, numeración de tickets repetible, QR de más de 6 cifras, licencia Comercio de Lavandería y fechas de uso del recibo en contratos mensuales.

## Novedades de 3.0.0-dev.25.13

- **Rubro Lavandería**: lista de precios por kilo, por prenda y servicios extra (editable, en Gs o $), orden de servicio L-000001 con cliente, celular con prefijo, kilos/prendas, observaciones (manchas, roturas, faltantes), fecha prometida, express, bolsas, seña y saldo.
- **Estados** Recibido → Lavando → Listo para retirar → Entregado (o Cancelado), filtros, búsqueda por número/cliente/teléfono y por el QR del comprobante; alertas de atrasadas y de listas sin retirar.
- **Cobro** de seña y saldo con la caja (recibo R-000001), entra al cierre como los demás rubros; **reporte** de órdenes, kilos, facturado y pendiente.
- **WhatsApp** desde tu WhatsApp (sin servidor): recibido, listo, entregado, recordatorio y lista de precios, con mensajes editables.
- **Impresión**: comprobante 58/80 mm con copia del cliente y del local (o talón) con QR, y etiqueta por bolsa; en Sunmi en negro puro.
- **Agregar a contactos del celular** junto al teléfono del cliente (abre «Nuevo contacto» rellenado, sin permisos) y WhatsApp que abre aunque el número no esté agendado (también Argentina +54).

## Novedades de 3.0.0-dev.25.12

- **Argentina: CUIT en lugar de RUC**. Empresas, datos del local, compras, recibos, documentos y contratos impresos usan CUIT (formato XX-XXXXXXXX-X, con control del dígito verificador) y DNI para personas. En Paraguay todo sigue con RUC y CI.
- **Etiquetas de góndola con margen para cortar**: unos 6 mm más de papel antes del corte (≈ 10 mm desde el número del código de barras), también entre etiquetas. Tickets y recibos, 3 mm más. Probado para rollo de 58 mm.
- **Sunmi con tildes y ñ**: «Seña», «Aclaración», «Recibí de» salen con sus letras.
- **Contrato de alquiler: 58 mm o A4**. «58 mm» imprime el mismo contrato achicado al rollo (en Sunmi, en negro puro); «A4» deja la hoja normal. Se recuerda la última elección.

## Novedades de 3.0.0-dev.25.11

- **Sunmi: ticket en blanco arreglado**. La impresora interna de la Sunmi no imprime el texto ESC/POS que manda la app (salía el papel en blanco y solo el QR). Ahora, solo en Sunmi, todo el texto (tickets, recibos, reimpresión, cierre Z, nota de crédito, comandas, etiquetas y la prueba) sale dibujado como imagen de 1 bit en negro puro. El QR y los códigos de barras siguen igual.
- **Prueba de impresión en Sunmi** con diagnóstico: un renglón como imagen y cuatro renglones de texto con distintas tablas de caracteres.
- **Bluetooth en Sunmi**: aviso claro «Prendé el Bluetooth para la impresora interna» y un reintento automático si falla la conexión.
- **PDF en Sunmi**: tickets y etiquetas en PDF de 58/80 mm se mandan al servicio de impresión como imagen en negro puro (los A4 no cambian).
- **Etiqueta de góndola más rectangular** (58 × 37 mm, como la del súper): nombre, nombre corto y fecha, precio por litro/kilo en letra chica; «$» chico y precio enorme; código de barras a lo ancho con el número abajo. Térmica y PDF de 58 mm.
- **Modo góndola** (menú de la caja): escaneá o buscá un producto, cambiale el precio y tocá «Guardar e imprimir etiqueta»; o juntá varios y «Imprimir etiquetas de los cambiados». Por la térmica elegida o en PDF.
- En celulares y tablets comunes lo demás sigue igual que en 25.10.

## Novedades de 3.0.0-dev.25.10

- **Terminales Sunmi (V2s y similares)**: la app detecta la Sunmi y usa su impresora interna sola (dispositivo «InnerPrinter»), directo por ESC/POS: tickets, recibos, cierre y etiquetas salen en negro nítido. Antes el ticket iba por el servicio de impresión de Android y salía en blanco. Si se eligió otra impresora, se respeta.
- **Montos en Sunmi**: «Paga con» y los campos de monto abren un teclado numérico grande en pantalla; tocar el buscador de la caja abre el teclado de Android aunque el modo escáner esté encendido.
- **Etiqueta de góndola en térmica 58 mm**: sin borde; nombre completo; nombre corto y fecha; contenido y precio por litro o kilo (p. ej. «170 G x 1 KG $ 61.764,71»); PRECIO GRANDE casi a todo el ancho; código de barras EAN-13 a todo el ancho con el número abajo; una tras otra con corte. Sin térmica, PDF de 58 mm. La hoja A4 de 21 etiquetas sigue.
- En celulares y tablets comunes todo sigue igual que en 25.9.

## Novedades de 3.0.0-dev.25.9 (incluye 25.8)

- **Mis rubros**: creá rubros con tu propio nombre (una cancha, clases, un club…), en blanco o basados en uno existente; elegí si emiten ticket o recibo y qué datos lleva el comprobante (Socio Nº, Mes, Alumno…), que el cajero completa al cobrar. Menú de la caja › «Mis rubros».
- **Diseño del comprobante por rubro**: logo, nombre de fantasía, RUC/CUIT, dirección, teléfono, texto de pie; mostrar u ocultar liquidación del IVA, vuelto, medio de pago y código QR; tamaño 58 mm, 80 mm o A4. Vista previa antes de guardar.

- **Multi-caja por Google Drive, activada**: en la caja, menú «Multi-caja». El dueño toca «Soy el dueño: Conectar Google» y aparece un QR; en cada celular extra se toca «Vincular este celular», se escanea el QR y se entra con la **misma cuenta de Google del dueño**. «Actualizar datos» (y al abrir la caja con internet) sube y baja ventas, movimientos de stock y productos. Los datos viajan cifrados a la carpeta oculta de la app en el Drive del dueño: sin servidor y sin costo.
- **Recibo para Alquileres**: los cobros de reservas (seña, a cuenta, saldo) salen como **RECIBO R-000001** (numeración propia): «Recibí de», el monto en números y en letras, bien alquilado, fechas de uso, n.º de reserva, seña / total pagado / saldo pendiente, medio de pago, firma y aclaración. Sin liquidación del IVA y con vuelto solo si hubo. En PDF y en la térmica de 58/80 mm.
- **Ticket o recibo por rubro**: venta de mercadería y gastronomía emiten ticket; alquileres y servicios profesionales, recibo. Se cambia en Ajustes › Formato del ticket.
- **Etapa de prueba de Google**: por ahora solo pueden entrar las cuentas de Google autorizadas. Si Google muestra «Esta app no está verificada», tocá «Continuar».

## Novedades de 3.0.0-dev.25.7

- **Reparto (pedidos a domicilio), sin servidor**: cargá el pedido (cliente, teléfono, dirección, monto) y seguilo de pendiente a en camino y entregado. El repartidor comparte su ubicación con el GPS del teléfono **solo cuando él toca el botón** y con su permiso (nada en segundo plano). El cliente recibe por WhatsApp un link de OpenStreetMap a esa ubicación. Para seguimiento en vivo se puede usar la ubicación en tiempo real de WhatsApp.
- **Más productos**: la base local suma productos de Brasil, Uruguay, Chile y Bolivia (90.001 en total). Fuente: Open Food Facts y proyectos hermanos, licencia [ODbL](datos/OFF_DATA.md).
- **Compartir mis productos (CSV)**: con tu consentimiento, armás un archivo con código de barras, nombre, marca y presentación de tus productos (nunca precios, costos, stock ni clientes) y lo mandás vos por WhatsApp o correo.
- **Multi-caja por Google Drive**: preparado pero apagado hasta configurar la cuenta de Google del comercio.
- Permiso nuevo: **ubicación** (solo en primer plano, para Reparto).

## Novedades de 3.0.0-dev.25.6

- **Argentina, billetes y montos grandes**: botones de $ 10 a $ 20.000 (el billete mayor vigente) y sin tope de 100.000 en el ticket, lo que paga el cliente, el cobro mixto y el vuelto. En «Otro pago» hay un botón «Otro monto» para tipear con cuánto paga.
- **La caja en la moneda del país**: retiros, ingresos, fondo y cierre muestran $ en Argentina (antes decía Gs.).
- **Cambio de país sin restos**: al pasar de Argentina a Paraguay (o al revés) la caja, los botones rápidos y los reportes muestran solo los productos y las ventas de ese país. No se borra nada: al volver, está todo.
- **Paraguay, varias monedas**: además de cobrar en Gs., $, R$ y US$ mezclados, ahora podés dar el **vuelto en la moneda que elijas** (unidades enteras y el resto en Gs.). El arqueo y el cierre separan cada moneda.
- **Argentina, precios de referencia SEPA**: 74.930 productos con código de barras (limpieza, vinos, perfumería, almacén…) con nombre, marca, presentación y **precio de referencia** (mediana nacional del 28/12/2026). Se precarga al dar de alta un producto y lo cambiás si no corresponde. Fuente: SEPA, Secretaría de Comercio de la Nación, licencia [CC BY 4.0](datos/SEPA_DATA.md).

## Novedades de 3.0.0-dev.25.5.3

- **Base de productos completa**: además de alimentos, la base incluida (sin internet) trae **higiene y perfumería** (Open Beauty Facts: desodorantes, shampoo, cremas…), **limpieza, bazar y otros** (Open Products Facts: lavandina, detergente…), **vinos y bebidas alcohólicas**, almacén, lácteos, golosinas y mascotas: **26.130 productos** de Paraguay y Argentina, sin filtro por categoría.
- **Búsqueda por internet en tres bases**: si el código no está en tu catálogo ni en la base incluida, se busca en Open Food Facts, después en Open Beauty Facts y después en Open Products Facts. Se envía solo el código de barras; el precio nunca se completa.
- Datos de productos: Open Food Facts, Open Beauty Facts y Open Products Facts, licencia ODbL. Extracto y script en [`datos/`](datos/OFF_DATA.md) y [`tools/off_extract.py`](tools/off_extract.py).

## Novedades de 3.0.0-dev.25.5.2

Cambios chicos de pantalla pensados para la tablet en horizontal (Minimercado / Kiosco):

- **Menú lateral ocultable**: botón **☰** en la barra para esconderlo o mostrarlo. En **Vender** y **Caja rápida** arranca oculto («modo cajero»); con el menú oculto, ☰ lo abre por encima y se cierra al elegir. En las demás pantallas se recuerda la última elección («Fijar menú al costado»).
- **Personalizar menú**: al final del menú, con pulsación larga sobre un ítem o en **Configuración**, destildá lo que no usás. Inicio, Vender y Configuración no se pueden ocultar; lo oculto se sigue abriendo desde «Personalizar menú».
- **Billetes rápidos** (1.000, 2.000, 10.000, 20.000…): ya no quedan cortados contra el borde; en tablet bajan de renglón y en el teléfono la fila muestra su barra de desplazamiento.
- **Más lugar para vender**: con el menú oculto, las teclas rápidas ganan columnas y el ticket se ensancha.
- **VUELTO en grande**: al confirmar un cobro con vuelto aparece «VUELTO $ 3.500» a pantalla casi completa unos segundos (se cierra solo, con un toque o con Enter, y no frena el siguiente ticket). También en Caja rápida, Varias monedas y mesa/turno. Se apaga o se cambia la duración en **Configuración › Ventas**.

## Novedades de 3.0.0-dev.25.5.1

Solo correcciones (revisión de uso antes de instalar), sin funciones nuevas:

- **Vender en teléfonos chicos**: con el teclado abierto (buscar por nombre) la pantalla se puede desplazar y el botón **Cobrar** ya no queda tapado.
- **Cobro y «Varias monedas»**: el botón **Confirmar cobro** sube por encima del teclado mientras escribís un monto, el RUC o el nombre.
- **Editar producto**: guardar la ficha (por ejemplo, para cambiar el precio) ya no borra el **proveedor** ni el **departamento** del producto.
- **Copiar a otro rubro**: la copia conserva **marca y presentación**.

## Novedades de 3.0.0-dev.25.5

- **Autocompletar productos por código de barras**: al escanear o tipear un código que no está en tu catálogo, la app propone nombre, marca y presentación. Busca primero en una **base incluida de 25.610 productos de Paraguay (2.482) y Argentina (23.638)** que funciona sin internet y, si no está, consulta **Open Food Facts** por internet (Open Products Facts y Open Beauty Facts como respaldo).
- **Solo se envía el código de barras** (ningún dato tuyo, de tu negocio ni de tus clientes). Las respuestas se guardan 7 días en el teléfono. Se apaga en Configuración › Carga rápida › «Buscar datos de productos en internet (Open Food Facts)».
- **El precio nunca se completa solo**: lo cargás vos, y siempre confirmás antes de guardar («Datos de Open Food Facts (ODbL), revisalos»).
- Datos de productos: Open Food Facts, licencia ODbL. El extracto incluido está publicado en [`datos/`](datos/OFF_DATA.md) bajo la misma licencia, con el script que lo genera ([`tools/off_extract.py`](tools/off_extract.py)).

## Novedades de 3.0.0-dev.25.4

- **Caja única para todos los rubros**: las mesas del Comedor (todo junto, por persona o partes iguales), las órdenes del Taller, los turnos de Peluquería, los pedidos de Distribuidora y las reservas de Alquileres se cobran con la misma pantalla de la caja: medios combinables, billetes rápidos y vuelto, varias monedas, promos automáticas, fiado con límite por cliente y factura.
- **Propina aparte** (Comedor y Peluquería), sugerida al 10 %, editable o sin propina; no entra en la venta ni en el IVA.
- **Precios en otra moneda** para la carta, los servicios y la mano de obra (US$, R$ o AR$), convertidos con la cotización del día.
- **Argentina**: centavos opcionales en pesos, cada venta guarda su moneda original (el ticket la respeta aunque cambies de país) y licencia por CUIT además de RUC.
- **Cotizaciones de otro país «a revisar»**: si cambiás de país, las cotizaciones cargadas en el anterior no se usan hasta que las cargues de nuevo. No se borra nada.
- **Códigos de barras**: EAN-13 opcional en el ticket térmico y etiquetas de góndola en PDF (hoja A4 de 21 etiquetas).

## Novedades de 3.0.0-dev.25.3

- **Corrige: en Argentina la caja, monto libre y cobro mostraban guaraníes.** El teclado de monto libre y su botón «Agregar», la moneda de cobro (ahora **ARS**, seleccionada por defecto), «Paga con», el vuelto, los avisos de venta, el ticket, el reporte por departamento y los presupuestos de Ferretería/Taller/Distribuidora salen en pesos ($).
- Si la caja se había configurado en Paraguay con pesos argentinos como moneda extra o principal, en Argentina esos pesos pasan a ser la moneda principal (sin borrar datos).
- El cambio de país se aplica al instante en la caja abierta y en Ajustes, sin reiniciar la app.
- En Paraguay no cambia nada.

## Novedades de 3.0.0-dev.25.2

- **País del comercio** (Ajustes › País y moneda, y en el asistente de primer uso): **Paraguay** por defecto, con todo como hasta ahora, o **Argentina**. Si ya usabas la app, quedás en Paraguay sin perder nada.
- **Argentina**: moneda principal en pesos ($); IVA 21 %, 10,5 %, 27 % y exento (contenido en el precio); CUIT/CUIL/DNI con control del dígito verificador del CUIT; condición frente al IVA del comercio y del cliente (Responsable Inscripto, Monotributo, Exento, Consumidor Final) y tipo de comprobante **sugerido** (A, B o C) solo como texto en el ticket no fiscal. El ticket y los reportes no mencionan DNIT, RUC ni SIFEN; el modo contador y los módulos fiscales de Paraguay se ocultan.
- **Factura electrónica ARCA**: el lugar del módulo ya está, **próximamente** (no envía nada).
- **Modo escáner**: en la caja el lector de códigos funciona sin que aparezca el teclado en pantalla (ícono de teclado para tipear a mano).
- **Ticket por rubro**: el encabezado lleva el nombre del comercio o del rubro de la venta, y cada rubro puede tener su propio formato (Comedor: mesa, mozo, propina sugerida; Farmacia: receta y lote; Taller: OT y vehículo…).
- **Monto libre por rubro**: Comedor, Peluquería, Taller y Alquileres usan su propio departamento.
- **Mesas vacías liberadas**: una mesa que queda sin ítems se libera sola.
- Pensado para sumar después otros países de habla hispana (Uruguay, Chile, México…): cada país es un perfil de datos.

## Novedades de 3.0.0-dev.25.1

- **Una sola caja para todos los rubros**: «Vender», «Caja rápida» y «Mostrador» (Farmacia y Ferretería) son la misma caja, con todo lo de dev.25: monedas con billetes rápidos (vuelto en Gs.), promos automáticas, tickets en espera, cobro con QR, «Otro pago», descuentos, cambio de cajero con PIN, devoluciones con nota de crédito y cierre por medio y moneda (Z). Farmacia sigue pidiendo la receta al cobrar y Ferretería mantiene listas de precio y presentaciones.
- **Monto libre automático**: tipeás el monto (hasta 7 dígitos) y Enter: se agrega directo al departamento por defecto (Almacén, IVA 10 %; en Verdulería, Verdura y frutas 5 %), sin preguntar nada. «6*1000» = 6 x Gs. 1.000. Si el número es un código cargado, va el producto; 8 dígitos o más es un código de barras (si no existe, alta rápida). El botón «Monto libre» solo pide el monto.
- En la caja ya no se elige departamento: la fila de departamentos queda oculta (se puede mostrar en Ajustes) y el departamento del monto libre se elige en Ajustes.
- Cada venta nueva arranca en la moneda principal del comercio (por defecto guaraníes).
- **Importar productos desde Excel 97-2003 (.xls)**: el listado de artículos que exportan sistemas de caja como «Software América» (Módulo Visualizador → Excel) se importa directo, sin convertirlo: mapeo de columnas, vista previa con errores, duplicados por código (actualizar u omitir) e informe. Si el .xls está dañado o cifrado, la app avisa que lo guardes como .xlsx o CSV.
- Correcciones: el límite de fiado por cliente ahora también frena los cobros de mesas, órdenes, turnos y pedidos; «Ajustes de la caja» desde el menú de la caja (Comedor y Alquileres no los tenían); un desborde de pantalla en la caja de Alquileres.

## Novedades de 3.0.0-dev.25

- **Multimoneda en la caja**: elegí qué monedas usa el comercio (Gs., AR$, R$, US$) y la principal. Cobrás en otra moneda con un toque (billetes rápidos de cada moneda) y el vuelto sale siempre en guaraníes. Cotización del día editable, con margen a favor del comercio y botón opcional para traer una cotización pública de referencia. La venta, la factura y el IVA siempre en Gs.
- **Precios en otra moneda**: en la ficha y en la carga rápida elegís la moneda del precio y del costo; «fijo en su moneda» se recalcula en Gs. al cambiar la cotización. Etiquetas de góndola con el precio en dos monedas.
- **Promos automáticas**: 2x1/NxM, combos a precio fijo, % por día u horario, % por medio de pago, % a productos por vencer y precio mayorista por cantidad, con prioridad y «no acumulable». Se aplican solas y se ven en el ticket. Cupones impresos que se validan al escanearlos. Efectividad de cada promo.
- **Devoluciones con nota de crédito**: buscás o escaneás el ticket (trae QR), devolvés todo o parte, se repone el stock y se devuelve por el medio original, en efectivo o como saldo a favor (vale). Descuenta los puntos ganados y baja el fiado. Con factura, arma el XML de la nota de crédito en PRUEBA (no se envía).
- **Cierre por medio de pago y moneda**: esperado contra contado, billetes físicos de cada moneda, observación, por cajero; cierre Z en la térmica y resumen del día para compartir (texto o PDF) con el menú del teléfono.
- **Cobro con QR**: cargás tu QR estático o alias (Mercado Pago, ueno, Bancard…) y al cobrar se muestra en pantalla completa con el monto; confirmás «Pagado».
- Además: cambio de cajero con PIN sin cerrar la caja, PIN del encargado para anulaciones/descuentos grandes, cajón sin venta y ventas bajo costo (con registro), hasta 3 ventas en espera, «6*» + escaneo, pago guiado en varias monedas, límite de fiado por cliente, comparativo con el mismo día de la semana pasada y alerta de faltantes por cajero.

## Novedades de 3.0.0-dev.24

- **Venta en dos acciones**: escaneás y tocás «Cobrar» (efectivo justo, o con «Paga con» si tipeás el monto). Sin pantalla de cobro, sin «¿Imprimir?», sin resumen para cerrar: un aviso de 3 s con «Deshacer» y «Reimprimir», y la caja queda vacía con el cursor en buscar. Vale en la Caja rápida (todos los rubros), en «Vender» y en el «Mostrador».
- **Ticket automático**: con impresora Bluetooth elegida, sale solo apenas se cierra el cobro (1 o 2 copias, y apertura del cajón de dinero si querés). Si la impresora está apagada o lejos, la venta no se pierde: aviso con «Reintentar» y el ticket queda en cola para la próxima venta.
- **La caja se abre sola** al primer cobro (fondo 0 y el último cajero); el conteo de billetes queda para el cierre.
- **«Otro pago»**: tarjeta, QR, transferencia, pago mixto, fiado y billetes para el vuelto, cuando hacen falta.
- **Carga rápida**: código nuevo → nombre y precio con el teclado listo, escaneo seguido con la cámara, nombre sugerido por código de barras (Open Food Facts, solo con internet) y categoría pendiente para completar después.
- Además: canje automático de puntos en el ticket, PIN opcional por cajero, reintegro de la entrega al anular una venta fiada, bip en «Vender» y «Mostrador», aviso de receta en la caja de farmacia, cantidades con decimales y peso con balanza en la Caja rápida, checklist de recepción en el taller.

## Novedades de 3.0.0-dev.23

- **Caja rápida en todos los rubros** (minimercado, verdulería, comedor, ferretería, farmacia, peluquería, taller, distribuidora y alquileres): grilla de teclas favoritas por rubro, búsqueda y escaneo con bip y vibración, descuentos por ítem y por ticket, varios tickets en espera a la vez y diseño para tablet con atajos de teclado (F2 buscar, F4 descuento, F6 espera, F12 cobrar).
- **Cobro mixto**: efectivo, transferencia, QR, débito, crédito y fiado combinados; botones de billetes de 2.000 a 100.000 y «Exacto» para el vuelto. Con fiado queda debiendo solo la parte fiada (lo demás se anota como entrega a cuenta).
- **Apertura y cierre con arqueo por billete y moneda**, diferencia (sobrante/faltante), cajero por turno, ingresos y retiros con motivo.
- **Firmas por rol en pantalla** (emite / entrega / recibe / autoriza) en presupuestos de ferretería, órdenes del taller y pedidos/remitos de la distribuidora, con PDF firmado.
- **Tarjeta de fidelidad** por puntos o sellos, canje y saldo por WhatsApp (mensaje que enviás vos).
- **Modo contador › Caja y rubros**: resumen del día o del mes por rubro (gravadas y exentas aparte), por medio de pago, por cajero y diferencias de arqueo.

## Novedades de 3.0.0-dev.22

- **Contrato de servicios al exterior automático**: desde el cliente o el contrato, «Generar contrato» arma el contrato bilingüe (manda el español) con tus datos de Facturación electrónica y los del cliente, la modalidad y el precio tal como los cargaste (sin conversión), el Anexo A de servicios y el Anexo B de hitos. La cláusula 2 (uso exclusivo en el exterior, cliente no residente, aviso y constancias) es fija. Si falta un dato, te dice cuál y te lleva al campo.
- **PDF A4** con número de contrato, páginas numeradas y SHA-256 del contenido en el pie; vista previa y compartir.
- **Firma electrónica**: firmás el PDF (PAdES) con tu .p12 de facturación u otro para documentos; la contraseña se pide en el momento y no se guarda. El cliente lo devuelve firmado y la app verifica las firmas y que la tuya siga intacta; si no tiene certificado, se registra su aceptación electrónica (firma simple) con constancia.
- **Checklist de la factura**: el contrato firmado por ambos (o aceptado) marca solo el respaldo «Contrato/pedido»; generado sin firmar queda como aviso parcial.

## Novedades de 3.0.0-dev.21

- **Nuevo rubro «Servicios de software al exterior»**: clientes del exterior (país, documento tributario, dirección), servicios exentos de IVA (desarrollo, mantenimiento, soporte, horas, abono mensual; nunca «licencia» ni «venta de software»), contratos con facturación automática por abono, horas o hitos, factura en guaraníes con el monto que cargás vos (el dato en dólares y el tipo de cambio quedan solo como nota) y checklist de respaldos (contrato, uso en el exterior, pago del exterior con comprobante). La nota de la DNIT (CV 428 / CV 677) está en la app, no en la factura.
- **Factura electrónica SIFEN** según el Manual Técnico v150: operación con cliente del exterior (B2F) e ítems exentos, leyenda del ambiente de prueba de la Guía de Pruebas, plazo de 72 h para enviar, KuDE con el país del cliente. **Producción bloqueada** hasta que la confirmes.
- **Clientes por rubro**: cada rubro ve sus clientes; una deuda nunca se duplica. Aviso «Revisar clientes» para los que quedaron sin rubro o con saldo en dos rubros. Alta de cliente desde el fiado.
- **«Vencen hoy»** cuenta lo mismo en Cobranzas y en el inicio (cuotas que vencen hoy).

## Novedades de 3.0.0-dev.20

- **Rediseño completo**: colores, letras y espacios unificados, buen contraste en claro y oscuro, botones de al menos 48 px.
- **Tablero de inicio nuevo**: tu negocio, RUC y fecha; los números que importan según tu rubro; ventas o cobros de 7/30 días y «Para hoy» ordenado por prioridad.
- **Un catálogo por rubro**: lo que cargás en el kiosco ya no aparece en la ferretería. «Compartir con otro rubro» crea una copia con su propio precio y stock.
- **Venta a crédito desde el cobro**: la entrega entra a la caja, el saldo pasa a un préstamo con cuotas automáticas y, si lo tenés activado, sale el pagaré.
- **Cuotas trimestrales y anuales** en los préstamos.

## Novedades de 3.0.0-dev.19

- **Alquileres** (rubro nuevo): cabañas, habitaciones, departamentos, quinchos o equipos por noche, día, hora, turno o mes, con temporada alta. Calendario de disponibilidad sin reservas superpuestas, tablero de recepción, **seña** (monto o %, con plazo y política de cancelación), depósito aparte, consumos, contrato temporal o mensual y recibo de seña.
- **Firma registrada del prestador**: la dibujás una vez y sale sola en el bloque que te corresponde (mutuante, beneficiario, locador o quien recibe), nunca en el de otra persona. Podés firmar a mano cuando quieras.
- **Anexo con copia de cédula** (frente y dorso) en pagaré, mutuo y contratos; si falta la foto, la app avisa y deja sacarla en el momento.
- **WhatsApp**: catálogo con «Pedir por WhatsApp» y cartel QR, bandeja de pedidos (compartir o pegar el mensaje) y recordatorios que no salen en domingo ni feriado.
- **Varias monedas**: precios en guaraníes con su equivalente en dólares, pesos y reales según tu cotización.

## Novedades de 3.0.0-dev.18.1

- **Contrato de mutuo más profesional**, sin notas en el documento: formato de escribanía (letra serif, texto justificado, blanco y negro, margen para encuadernar, cláusulas «PRIMERA: OBJETO.-» con guiones de relleno, montos en letras y números). El aviso de tasa alta se ve solo en la pantalla antes de generar.
- **Cuotas automáticas**: cargás monto, interés, cantidad de cuotas y frecuencia, y la app arma sola las fechas y los montos (fin de mes y años bisiestos incluidos). Ajustar una cuota puntual es opcional.
- **Firma por roles**: antes de cada firma se ve en grande quién firma (mutuante, mutuario, fiador, testigos; en el pagaré, librador y avalista), con «Firma 2 de 4» y confirmación. Testigos opcionales (hasta 2) en el contrato.
- **Pagaré y constancia de cancelación** con el mismo formato; **recibo de dinero** rediseñado (media hoja A5, ideal para WhatsApp e impresión en blanco y negro).

## Novedades de 3.0.0-dev.18

- **Contrato de mutuo** (préstamo de consumo, Código Civil arts. 1292–1297) vinculado al pagaré, con cronograma, fiador opcional, certificación notarial opcional y **aviso si la tasa supera el límite usurario del BCP**. Modelo orientativo: conviene que lo revise un abogado o escribano.
- Al cancelar un préstamo: **constancia de cancelación total** (PDF, con devolución o inutilización del pagaré) y **tarjeta de agradecimiento** para WhatsApp (imagen o PDF, texto editable).
- **Modo Contador** en Cobranzas: resumen mensual (PDF, CSV, JSON) con IVA 10 % sobre intereses e IRE/IRP según la Ley 6380, obligaciones y parámetros. Documento interno: no reemplaza Marangatu.
- **Documentos** con tipos y filtros (fotos cifradas dentro de la app, fuera de la galería); exportar el certificado SIFEN protegido.
- Asistente con importes verificables, control de comprobantes duplicados, reglas fiscales con vigencia, respaldo con contraseña de recuperación y verificación, panel de diagnóstico.
- **Diseño nuevo** con modo oscuro.

## Novedades de 3.0.0-dev.17.2

- **Importar productos de otro sistema de cobro**: Excel (.xlsx), CSV o TXT (cualquier separador y codificación). Las columnas (código, descripción, precio, costo, stock, IVA, rubro, unidad, proveedor) se reconocen solas; mapeo a mano y plantillas por sistema; precios con formato 1.234.567 o 1.234,50; vista previa con errores por fila; actualizar o crear; elegir rubro y departamento; **deshacer** la última importación.
- **Exportar** los productos a CSV o Excel y **plantilla vacía** para cargar desde cero.
- **Pedir ayuda por mail** (con versión, ID de equipo y licencia) y aviso de **licencia por vencer** con «Pedir renovación por mail».
- **Aviso de versión nueva** dentro de la app (una vez por día; sin Internet no molesta) y «Buscar actualizaciones» en Acerca de. Sin permisos nuevos.

## Novedades de 3.0.0-dev.17.1

- **Verdulería**: venta por kilo, unidad o atado, PLU, tara, merma con motivo, precios del día y compra por bulto con costo por kg y margen. **Balanza**: etiqueta EAN-13 con peso o precio, balanza Bluetooth (SPP o BLE) con Systel, Kretz y CAS, simulador y peso manual.
- **Venta por monto libre con departamento** (Pan, Verdura, Almacén…): se tipea el monto y se toca el departamento; el IVA lo pone el departamento (editable solo en Ajustes). Reporte por departamento.
- **Caja**: vuelve sola a venta nueva después de cobrar («Ver / Imprimir»), atajos de teclado (Enter, F1–F8, F12, Supr) y quitar el último ítem.
- **Catálogo de rubros**: tus rubros arriba y el resto en «Otros rubros». Productos, ventas y tableros separados por rubro (con opción de compartir).
- Correcciones: aviso de emisor incompleto antes de cobrar (ticket interno no fiscal y botón para completar), aviso de licencia sin RUC, stock negativo en la demo. Sin permisos nuevos.

## Novedades de 3.0.0-dev.17

- **Rubros** con tablero propio y datos de ejemplo, sobre la caja común del Minimercado: **Comedor / Copetería** (mesas, comandas, cuenta dividida), **Ferretería / Corralón** (venta fraccionada, listas de precio, presupuestos PDF), **Farmacia** (lotes, vencimientos, venta FEFO, recetario de apoyo), **Peluquería / Servicios** (agenda, comisiones), **Taller mecánico** (órdenes, historial por vehículo) y **Distribuidora / Preventa** (pedidos, hoja de carga y de ruta).
- **Modo contador**: conciliación bancaria (CSV, Excel o texto), planilla IPS, RG 90 mensual y anual con egresos, portal del cliente en el servidor del estudio y lista de envíos SIFEN pendientes (no envía nada).
- **Diseño renovado**: tableros con indicadores y gráfico de 7 días, asistente de primer uso, buscador global, vista de tablet y contraste AA en claro y oscuro.
- **Licencias por plan** (Básico, Comercio, Contador, Completo o a medida). Las licencias ya emitidas siguen con acceso total. Sin permisos nuevos.

## Novedades de 3.0.0-dev.16

- **Minimercado / Kiosco** ampliado: **ticket en impresora térmica Bluetooth** ESC/POS de 58 u 80 mm (no fiscal, con PDF como alternativa), **lector de código de barras inalámbrico** (Bluetooth/USB en modo teclado), **carga rápida** de productos, **modo caja** a pantalla completa (billetes rápidos, vuelto, pago mixto), **fiado** con los clientes de Cobranzas, **botones rápidos** y **venta por peso**, **precios masivos** por porcentaje, **devoluciones parciales**, aviso de stock bajo y más vendidos por período.
- Permiso nuevo: «Dispositivos cercanos» (Bluetooth), solo para conectar la impresora ya emparejada.

## Novedades de 3.0.0-dev.15

- **Minimercado / Kiosco** (micro app nueva, 100 % en el teléfono): productos con **código de barras por cámara**, IVA 10 % / 5 % / exento y stock con alertas de stock bajo; **venta rápida (POS)** con cobro en efectivo (con vuelto), transferencia, tarjeta o QR y **ticket en PDF** por WhatsApp; compras a proveedores; **caja** con apertura, arqueo y reporte del día; más vendidos y margen. Cada venta y compra entra sola al **libro IVA** (factura electrónica en modo prueba, sin envío a la DNIT).
- Arreglado: error «database_closed» tras un rato de uso (la tarea en segundo plano cerraba la base).

## Novedades de 3.0.0-dev.14

- **Pagarés** visibles en todas partes (lista propia, ficha del cliente, préstamo e historial) con visor de PDF dentro de la app; **pagaré automático** al crear un préstamo con control de los requisitos del Art. 1535 del Código Civil, **firma en pantalla** y registro de firma.
- **Cobro → recibo al instante** y envío del **PDF por WhatsApp**; fotos de la cédula (frente y dorso); diseño renovado.
- Tres micro-apps nuevas en Cobranzas: **Vencimientos** (hoy, próximos 7 días y vencidas, con recordatorio por WhatsApp listo para que vos lo envíes), **Cierre de caja** diario (capital, interés, mora, medios de pago y recibos, en PDF para compartir) y **Copia automática** diaria cifrada en el teléfono (últimas 7, exportar y restaurar). Todo local, sin nube.

## Novedades de 3.0.0-dev.13

- **Cobranzas** (estilo CobraStats, 100 % en el teléfono): clientes con búsqueda e historial, préstamos ligados a clientes con plan de cuotas y vencimientos, cobros con recibo interno, cartera vencida por tramos (1-7, 8-30, 31-60, más de 60 días) e **interés por mora** configurable, recordatorios por **WhatsApp** con plantillas editables, caja diaria, gastos, reportes en PDF, simulador con tabla de amortización, escenarios, refinanciación, documentos, firmas presenciales, garantías y bitácora.
- **Importar desde CobraStats**: clientes, préstamos, cobros/recibos históricos, pagarés, documentos, recordatorios y plantillas (CSV, JSON o .zip), sin duplicados.
- **Copia de seguridad cifrada** de toda la app (AES-256-GCM con contraseña), restaurable.

## Novedades de 3.0.0-dev.12

- **Recibos de cobro internos** (no fiscales): numeración propia por empresa, «Recibí de», monto en letras en guaraníes, forma de pago, capital, interés, saldo pendiente y cuotas, firma del deudor en pantalla y firma/sello del cobrador. PDF A4 (original y duplicado), envío por WhatsApp, historial y anulación (queda marcado ANULADO). Cada recibo aclara: «RECIBO INTERNO – NO ES DOCUMENTO ELECTRÓNICO SIFEN · Comprobante sin validez fiscal».
- **Préstamos simples**: interés fijo por cuota o sistema francés; el recibo calcula solo capital, interés y saldo.
- Arreglo: «Nuevo documento» de facturación electrónica ya no se cierra al abrirlo sin ítems.

## Novedades de 3.0.0-dev.11

- **Licencias**: 15 días de prueba gratis; después, una licencia por empresa (RUC + DV) atada al teléfono. Se activa sin Internet pegando el código en Ajustes → Licencia; «Liberar licencia» para pasarla a otro teléfono.
- **Varias empresas** en el mismo teléfono, cada una con sus datos separados.
- **Importar comprobantes recibidos**: XML de SIFEN y fotos/QR del KuDE en lote, sin repetidos y con control de montos absurdos.
- **KuDE por WhatsApp**, **alertas** de vencimientos, topes y timbrado, **Creador** y diagnóstico sin datos personales.
- Vencimientos corridos por **feriados (Ley 7544/2025)**, **retenciones de IVA** (Dto. 3107/2019) e IVA de servicios personales (Dto. 8175/2022). Son estimaciones: verificá con la DNIT y tu contador.

## Novedades de 3.0.0-dev.10

- **Probar sin RUC**: «Cargar datos de ejemplo» completa un emisor ficticio, un certificado de prueba, un cliente y dos productos; «Emitir factura de prueba» firma una factura y abre su KuDE (3 toques). Un botón borra los datos de ejemplo y abre el asistente para tus datos reales; los documentos de prueba quedan marcados PRUEBA.
- **Errores claros**: si falta un dato del emisor, la app dice cuál y te lleva a ese campo.
- **Asistente «Cargar mis datos reales»**: RUC y DV, razón social, actividades, dirección, timbrado, establecimiento y punto, CSC, certificado, ambiente y habilitación, con resumen de lo que falta.
- **Impuestos y contabilidad**: perfil y sugerencia de régimen; liquidaciones estimadas de IVA, IRE General, IRE SIMPLE, RESIMPLE e IRP; libro diario, mayor, balance de sumas y saldos, estado de resultados y cierre de ejercicio (PDF, Excel, CSV); calendario de vencimientos según tu RUC. Son estimaciones: verificá con la DNIT y tu contador.

## Novedades de 3.0.0-dev.9

- Facturación electrónica SIFEN en **modo prueba**: factura, nota de crédito, nota de débito y autofactura; firma digital, CDC, QR y KuDE en A4 o ticket de 80 mm para ver y compartir.
- Configuración del emisor (RUC, timbrado, establecimiento, punto de expedición, CSC, ambiente) y carga del certificado .p12/.pfx, o generación de un certificado de prueba.
- Catálogos de clientes y productos (IVA 10 %, 5 % y exento).
- Los documentos de prueba llevan la leyenda «SIN VALIDEZ FISCAL – PRUEBA» y **no se envían a la DNIT**. La app muestra la lista de lo que falta para habilitar el envío real.

## Cómo instalar

1. Descargá el APK desde el teléfono.
2. Abrí el archivo. Si Android avisa que es de origen desconocido, activá "Permitir de esta fuente".
3. Tocá Instalar. Si aparece Play Protect, elegí "Instalar de todas formas".
4. Abrí la app y cargá tu RUC.

Para actualizar, instalá la versión nueva encima: tus datos se conservan.

Contador DNIT PY no es una aplicación oficial de la DNIT ni sustituye la revisión de un contador.

Créditos: euchg.
