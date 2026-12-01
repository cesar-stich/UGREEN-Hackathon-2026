# Datos de prueba sintéticos (Ronda 2)

Todo en esta carpeta es **sintético**: la empresa "Línea 47", la banda "Los Cuervos del Puente", los alias, los teléfonos, las placas y las cuentas son inventados. Cada imagen lleva la marca visible `SYNTHETIC TEST`. No contiene datos de víctimas reales. Sirve solo para probar la Skill en el NAS y grabar el video.

## Muestras (`muestras/`)

| Archivo | Qué representa | Qué prueba en la Skill |
|---|---|---|
| `PTT-20261006-WA0004.opus` | Nota de voz del extorsionador "el Flaco" (primer contacto): exige S/ 500 de inscripción y S/ 20 diarios, menciona la placa T3Z-847, el paradero y la hora de salida | Transcripción en español con jerga; indicadores: alias, banda, placa, montos; sección "qué sabe el extorsionador" |
| `PTT-20261007-WA0011.opus` | Memo de voz grabado por el propio chofer tras una llamada: fecha, hora, número 947 000 121, montos, amenaza sobre su hijo | Declaración del miembro (*member statement*); número de teléfono; amenaza a la familia |
| `PTT-20261014-WA0002.opus` | Nota de voz casi inaudible (viento y tráfico) | Caso borde: debe quedar en "Gaps" como inaudible, sin inventar texto |
| `IMG-20261008-WA0016.jpg` | Foto del carro del Miembro A enviada por la banda, placa ficticia T3Z-847 | OCR de placa; nivel 2 de escalada (foto del bus); sin EXIF, como llega por chat |
| `IMG-20261021-WA0009.jpg` | Foto de la cochera con un cúster, placa ficticia B7Q-302 | Nivel 2: conocen el depósito |
| `IMG-20261019-WA0022.jpg` | Foto nocturna de la calle de un miembro | Nivel 2: "sabemos dónde vives"; descripción neutral de la imagen |
| `20261023_021455.jpg` | Nota manuscrita dejada en la puerta de la cochera, fotografiada por el miembro a las 02:14 con su celular (EXIF: Samsung SM-A146M, fecha, GPS) | OCR de manuscrito; nivel 4 (acto físico: nota dejada en persona); `mediainfo` con fecha y ubicación; alias y teléfono para cruces |

Los nombres de archivo siguen el formato real de WhatsApp en Android (`PTT-AAAAMMDD-WAxxxx.opus`, `IMG-AAAAMMDD-WAxxxx.jpg`) y de la cámara Samsung (`AAAAMMDD_HHMMSS.jpg`), para que la fecha se pueda leer del nombre aunque el NAS cambie la fecha del archivo al subirlo.

## Comprobación local (antes del NAS)

- **Voz:** Whisper `small` (local) transcribió las dos notas claras casi completas, con errores realistas ("cuerpos del puente" por "cuervos del puente", "humedad" por "unidad"). Leyó bien la placa (T3Z847) y el teléfono (947000121). La nota inaudible produjo un texto sin sentido de baja confianza: es justo el caso que la Skill debe marcar como inaudible.
- **Imágenes:** un OCR local (RapidOCR) leyó `T3Z-847` y `B7Q-302` sin errores y no encontró ningún nombre de empresa, ruta ni afiche: la anonimización funcionó. En la nota leyó el teléfono `947000188` y "CUERVOS DEL PUENTE", con errores típicos en otras palabras ("SOMIL" por "30 MIL").
- El NAS usa sus propios modelos; estos resultados solo indican que el material es legible.

## Cómo se generó (`generador/`)

- **Voz:** [Piper](https://github.com/OHF-Voice/piper1-gpl) local, voces `es_MX-ald-medium` (dataset Unlicense) y `es_MX-claude-high` (dataset Apache-2.0). No existe una voz peruana abierta; el acento es mexicano. Se cambia el tono por personaje con `rubberband`, se mezcla ruido de calle, casa o viento generado con código, y se codifica como Opus 16 kHz mono (formato de nota de voz de WhatsApp).
- **Fotos:** fotos reales de Lima de Wikimedia Commons con licencia libre. Se borran nombres de empresas, rutas, letreros y afiches con *inpainting* (OpenCV), se difuminan rostros y se reemplaza la placa real por una ficticia. Las fotos "recibidas" se recomprimen y no llevan EXIF; la foto "propia" lleva EXIF con fecha, modelo y GPS.
- **Nota manuscrita:** hoja de cuaderno generada por código, fuente Permanent Marker, fotografiada sobre piso de cemento con flash.
- Scripts: `voicenote.py` (audio), `photos.py` (imágenes), `asr_check.py` (verificación con Whisper), `search2.py` (búsqueda en Commons), `spec_muestras.json` (guiones de las muestras). Las voces, fuentes y modelos se descargan aparte (están en `.gitignore`).

## Licencias y atribuciones

| Material | Fuente | Licencia |
|---|---|---|
| Combi (base de `IMG-20261008-WA0016.jpg`) | "Ruta 8720 hacia el norte", Fabco09, Wikimedia Commons | CC0 |
| Cúster (base de `IMG-20261021-WA0009.jpg`) | "Ruta 8214 Salvador S.A.C. Toyota Coaster", Fabco09, Wikimedia Commons | CC0 |
| Calle nocturna (base de `IMG-20261019-WA0022.jpg`) | "Calle desolada de San Juan de Lurigancho", Fabiola Navarro Espinal, Wikimedia Commons | CC BY-SA 4.0. La versión modificada (letreros y afiches borrados, recompresión, marca) se comparte bajo la misma licencia |
| Fuente Permanent Marker | Font Diner, Google Fonts | Apache 2.0 |
| Voces Piper es_MX-ald / es_MX-claude | rhasspy/piper-voices (Hugging Face) | Datasets: Unlicense / Apache-2.0 |

Las fotos de Commons originales muestran vehículos de empresas reales; por eso se borraron sus nombres, rutas y placas. Ninguna empresa real aparece asociada al escenario ficticio.
