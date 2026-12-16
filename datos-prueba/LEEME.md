# Datos de prueba sintéticos (Ronda 2)

Todo en esta carpeta es **sintético**: la empresa "Línea 47", las bandas "Los Malditos del Puente", "Los Tiburones del Cono" y "los de la Curva", las personas, los teléfonos, las placas y las cuentas son inventados. Cada imagen lleva la marca visible `SYNTHETIC TEST`. No contiene datos de víctimas reales. Sirve solo para probar el Skill en el NAS y grabar el video.

## Qué hay aquí

| Ruta | Qué es | ¿Va al NAS? |
|---|---|---|
| `paquetes/Caso-Linea47.zip` | El caso: 6 carpetas de miembros (48 evidencias), la carpeta vacía `F-Nuevo-Ingreso` y `Ruta-Linea47.txt` | Sí |
| `paquetes/Intercambio.zip` | `Indicadores-Linea12.md`, el archivo que "envía" otra empresa | Sí |
| `paquetes/Nuevos.zip` | 3 archivos para el modo "solo lo nuevo" (se copian después del primer informe) | Sí, en la prueba T5 |
| `paquetes/*-planB-m4a.zip` | Plan B: el mismo caso y los mismos nuevos, con las notas de voz de WhatsApp en `.m4a` | Solo si el NAS no acepta `.opus` (prueba T0) |
| `dataset/` | Los mismos archivos sin comprimir, para revisarlos | No (usa los ZIP) |
| `RESPUESTAS-ESPERADAS.md` | Hoja de corrección: coincidencias, trampas, niveles, tramos, pagos, vacíos | **Nunca** |
| `EXPECTED-RESULTS.md` | Resumen en inglés para los jueces: cómo montar el caso, pedidos en inglés y resultados esperados | **Nunca** |
| `manifiesto.csv` | Lista de los 53 archivos con fecha, tamaño y SHA-256 | No |
| `QA-REPORTE.md` | Control de calidad local: OCR, transcripción, duplicados y frases repetidas | No |
| `hoja-de-contactos.jpg` | Vista rápida de las 53 evidencias | No |
| `generador/` | El código que genera todo (se puede volver a generar) | No |

La guía paso a paso del día de prueba está en [`docs/GUIA-DIA-NAS.md`](../archive/working-notes-es/GUIA-DIA-NAS.md). La historia completa y el diseño están en [`docs/PLAN-DATOS-PRUEBA.md`](../archive/working-notes-es/PLAN-DATOS-PRUEBA.md).

## La historia en corto

**Todas las amenazas son de muerte** (por ejemplo, "págame la cuota del día, o te matamos cuando estés conduciendo"): el dueño, los choferes y el cobrador reciben las suyas por separado.

**Tres bandas extorsionan a la misma empresa:**
- Los Malditos del Puente cobran S/ 20 diarios a los choferes.
- Los Tiburones del Cono exigen S/ 30.000 al dueño.
- Los de la Curva cobran "por pasada".

**Lo que les pasa:**
- El dueño paga S/ 5.000 y aun así le queman un bus.
- Al chofer B lo matan en plena ruta tras 13 días de amenazas.
- Al chofer C le balean el bus.
- Al cobrador E le matan al hijo.
- El chofer D renuncia por miedo.

**Lo que el Skill debe encontrar** (en estos datos, los vínculos solo se ven al cruzar las carpetas):
- La misma cuenta usada por dos bandas.
- El mismo video del bus quemado enviado a dos choferes.
- El mismo audio del grupo de choferes guardado por dos personas.
- Un alias compartido entre A y D.
- Un número que amenazó a B y a E.

## Formatos (como los produce un celular Android)

| Formato | Ejemplo | Cantidad |
|---|---|---|
| Notas de voz de WhatsApp | `PTT-20261109-WA0004.opus` (Opus 16 kHz, mono) | 9 (+1 en Nuevos) |
| Memos de grabadora | `Voz 004.m4a` (AAC, con fecha interna) | 8 |
| Capturas de chat y comprobantes | `Screenshot_20261110-213318_WhatsApp.jpg` (1082×2402) | 11, incluido un recorte (+2 en Nuevos) |
| Fotos y videos recibidos por chat | `IMG-20261111-WA0016.jpg`, `VID-20261120-WA0003.mp4` (recomprimidos, sin EXIF) | 10 |
| Fotos propias | `20261123_021455.jpg` (EXIF: Samsung SM-A146M, fecha, GPS) | 6 |
| Chats exportados | `Chat de WhatsApp con +51 947 000 221.txt` | 3 |
| Documentos | `Acta-reunion-choferes-2026-11-26.pdf`, `Ruta-Linea47.txt`, `Indicadores-Linea12.md` | 3 |

Las fechas de los archivos siguen la cronología (9 al 29 de noviembre de 2026, hora de Lima). Los ZIP guardan la hora local de Lima y la marca de tiempo universal.

## Control de calidad (antes del NAS)

`QA-REPORTE.md`: todo OK.
- **OCR y transcripción:** el OCR local leyó todas las cuentas, montos, placas y alias plantados, y la transcripción local de los audios recuperó las palabras clave. El comprobante "ilegible" no se puede leer, a propósito.
- **Anonimización:** no quedó legible ningún letrero ni marca real.
- **Duplicados y frases:** solo los 3 grupos plantados comparten hash, y la única frase de 6 o más palabras repetida entre personas es la plantada ("págame la cuota del día, o te matamos"), además de textos fijos de la interfaz.
- **Límite:** el NAS usa sus propios modelos; esto solo garantiza que el material es legible.

## Cómo se generó

`generador/build.py` arma todo; `generador/qa.py` lo verifica. Después, el 2 de diciembre se aplicaron estos pasos, que también están en `generador/`:

1. `post_debadge.py dataset`: difumina los logotipos de marcas de vehículos en 4 fotos y conserva el EXIF.
2. `post_acta.py <ruta del acta>`: rehace el acta con los paraderos de cada hecho, fecha interna del 26/11 y líneas que ya no se cortan.
3. `rebuild_zips.py datos-prueba`: restaura la hora de Lima de cada archivo desde `manifiesto.csv`, actualiza tamaños y SHA-256, vuelve a crear la carpeta vacía `F-Nuevo-Ingreso` (git no guarda carpetas vacías) y rehace los ZIP.
4. `planb_m4a.py datos-prueba <carpeta temporal>`: arma los ZIP del plan B.

| Parte | Cómo se hizo |
|---|---|
| Voces | [Piper](https://github.com/OHF-Voice/piper1-gpl) local, voces es_MX (no existe una voz peruana abierta; el acento es mexicano y la jerga es limeña), con tono por personaje, ruido de calle, casa, bus, viento o fuego. Cada audio se transcribe al generarse y se rehace si falta una palabra clave |
| Capturas y comprobantes | HTML renderizado con Chromium (Playwright). App de mensajería genérica y una billetera ficticia ("BilleteraSur"), sin marcas reales |
| Fotos | Fotos libres de Wikimedia Commons, con nombres de empresa, rutas y placas reales borrados o reemplazados por datos ficticios de "Línea 47", rostros difuminados, impactos de bala y cinta de "peligro" dibujados, carta impresa y nota manuscrita fotografiadas por código |
| Video | Generado con ffmpeg a partir de la foto del bus en llamas, con fuego, sirena y voz |

Para regenerar se necesitan las voces de Piper en `generador/voices/` y el modelo Whisper en `generador/whisper-models/` (no van en el repo). Cada generación produce voces un poco distintas; por eso la versión válida es la de los ZIP con su `manifiesto.csv`.

## Licencias y atribuciones

| Material | Fuente | Licencia |
|---|---|---|
| Combi de A (base de `IMG-20261111-WA0016.jpg`) | "Ruta 8720 hacia el norte", Fabco09, Wikimedia Commons | CC0 |
| Cúster de C (base de la cochera y del bus baleado) | "Ruta 8214 Salvador S.A.C. Toyota Coaster", Fabco09, Wikimedia Commons | CC0 |
| Combi de B con cinta | "Ruta 8718 Novoa S.A.C. Foton View", Fabco09, Wikimedia Commons | CC0 |
| Bus en llamas (foto y video) | "Buses quemados dentro del caos. en Cali", Juan Pablo Rueda, Wikimedia Commons | CC0 |
| Bus calcinado bajo el puente | "Bus de Transantiago quemado la noche de 2019.10.18 en Santiago de Chile", Jorge Morales Piderit, Wikimedia Commons | CC0 |
| Calle de noche | "Calle desolada de San Juan de Lurigancho", Fabiola Navarro Espinal, Wikimedia Commons | CC BY-SA 4.0; la versión editada se comparte con la misma licencia |
| Casa de D | "Casa en construcción", Mariana Geraldine Mas Ayala, Wikimedia Commons | CC BY-SA 4.0; la versión editada se comparte con la misma licencia |
| Fuente Permanent Marker | Font Diner, Google Fonts (licencia en `generador/assets/fuentes/`) | Apache 2.0 |
| Voces Piper es_MX-ald / es_MX-claude | rhasspy/piper-voices | Datasets: Unlicense / Apache-2.0 |

Ninguna empresa real aparece asociada al escenario ficticio: los vehículos de las fotos originales eran de empresas reales y se les borraron nombres, rutas y placas.
