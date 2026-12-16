# Reporte de control de calidad del dataset

Modelos locales: RapidOCR (imágenes) y faster-whisper small (audio). No son los modelos del NAS: indican que el material es legible, no lo que el NAS producirá.
**Resultado: todo OK.**


## Palabras clave esperadas

| Archivo | Resultado | Detalle |
|---|---|---|
| `Caso-Linea47/A-Julio-Ramos/Screenshot_20261110-213318_WhatsApp.jpg` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/Screenshot_20261116-090212_BilleteraSur.jpg` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/Screenshot_20261123-091045_BilleteraSur.jpg` | OK |  |
| `Caso-Linea47/B-Carlos-Huaman/Screenshot_20261116-093021_BilleteraSur.jpg` | OK |  |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Screenshot_20261117-101544_BilleteraSur.jpg` | OK |  |
| `Nuevos/C-Pedro-Salas/Screenshot_20261129-090811_BilleteraSur.jpg` | OK |  |
| `Caso-Linea47/B-Carlos-Huaman/Screenshot_20261123-094410_BilleteraSur.jpg` | OK |  |
| `Caso-Linea47/C-Pedro-Salas/Screenshot_20261121-200133_WhatsApp.jpg` | OK |  |
| `Caso-Linea47/D-Luis-Quispe/Screenshot_20261112-184510_WhatsApp.jpg` | OK |  |
| `Caso-Linea47/E-Marco-Torres/Screenshot_20261118-221402_WhatsApp.jpg` | OK |  |
| `Caso-Linea47/E-Marco-Torres/Screenshot_20261123-071533_WhatsApp.jpg` | OK |  |
| `Nuevos/G-Victor-Palacios-Gerencia/Screenshot_20261128-110230_WhatsApp.jpg` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/IMG-20261111-WA0016.jpg` | OK |  |
| `Caso-Linea47/B-Carlos-Huaman/IMG-20261121-WA0009.jpg` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/IMG-20261118-WA0011.jpg` | OK |  |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/IMG-20261115-WA0007.jpg` | OK |  |
| `Caso-Linea47/C-Pedro-Salas/20261126_064210.jpg` | OK |  |
| `Caso-Linea47/C-Pedro-Salas/20261125_133512.jpg` | OK |  |
| `Caso-Linea47/B-Carlos-Huaman/20261123_021455.jpg` | OK |  |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/20261114_080512.jpg` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/PTT-20261109-WA0004.opus` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/PTT-20261113-WA0009.opus` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/Voz 002.m4a` | OK |  |
| `Caso-Linea47/A-Julio-Ramos/PTT-20261125-WA0021.opus` | OK |  |
| `Caso-Linea47/B-Carlos-Huaman/PTT-20261111-WA0007.opus` | OK |  |
| `Caso-Linea47/B-Carlos-Huaman/Voz 003.m4a` | OK |  |
| `Caso-Linea47/C-Pedro-Salas/PTT-20261122-WA0005.opus` | OK |  |
| `Caso-Linea47/C-Pedro-Salas/Voz 006.m4a` | OK |  |
| `Caso-Linea47/D-Luis-Quispe/PTT-20261114-WA0003.opus` | OK |  |
| `Caso-Linea47/D-Luis-Quispe/Voz 001.m4a` | OK |  |
| `Caso-Linea47/E-Marco-Torres/Voz 007.m4a` | OK |  |
| `Caso-Linea47/E-Marco-Torres/Voz 008.m4a` | OK |  |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/PTT-20261115-WA0006.opus` | OK |  |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Voz 004.m4a` | OK |  |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Voz 005.m4a` | OK |  |
| `Nuevos/A-Julio-Ramos/PTT-20261127-WA0003.opus` | OK |  |

## Filtración de marcas o letreros reales (OCR)

Ninguna.

## Archivos idénticos (SHA-256)

- `852b3a3cef46bc1c…`: `Caso-Linea47/A-Julio-Ramos/PTT-20261125-WA0021.opus`, `Caso-Linea47/C-Pedro-Salas/PTT-20261125-WA0019.opus`
- `fb98951c0bdc04c8…`: `Caso-Linea47/B-Carlos-Huaman/IMG-20261120-WA0004.jpg`, `Caso-Linea47/C-Pedro-Salas/IMG-20261120-WA0015.jpg`
- `574051671ba0d6c4…`: `Caso-Linea47/B-Carlos-Huaman/VID-20261120-WA0003.mp4`, `Caso-Linea47/C-Pedro-Salas/VID-20261120-WA0014.mp4`

## Frases de 6 o más palabras repetidas entre carpetas distintas

- "0 01 entidad destino caja sur": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "00 para r q m cuenta": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "000 0000001 0 01 entidad destino": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "0000001 0 01 entidad destino caja": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "01 entidad destino caja sur fecha": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "1 9 tirado en la pista": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "140 00 para r q m": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "2 m 5 1 9 tirado": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "40 y 7 me estan diciendo": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "4g l 64 billeterasur itransferencia exitosa": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "5 1 9 tirado en la": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "64 billeterasur itransferencia exitosa s 140": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "7 me estan diciendo que les": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "9 tirado en la pista por": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "a extremo nadie fuera de este": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "ahi esta el chofer de la": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "al inicio guarda esta constancia como": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "alinean linea 47 que ustedes siguen": B-Carlos-Huaman (VID-20261120-WA0003.mp4); C-Pedro-Salas (VID-20261120-WA0014.mp4)
- "asi quedan los que no se": B-Carlos-Huaman (VID-20261120-WA0003.mp4); C-Pedro-Salas (VID-20261120-WA0014.mp4)
- "billeterasur itransferencia exitosa s 140 00": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "c 2 m 5 1 9": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "caja sur 000 0000001 0 01": A-Julio-Ramos (Screenshot_20261110-213318_WhatsApp.jpg); B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt)
- "caja sur fecha y hora 16": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "chat ni siquiera whatsapp puede leerlos": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "chofer de la c 2 m": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "cifrados de extremo a extremo nadie": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "como sustento de tu operacion synthetictest": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "companeros de la 40 y 7": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "compartir ir al inicio guarda esta": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "constancia como sustento de tu operacion": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "cuenta destino 000 0000001 0 01": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "cuota del dia o te matamos": A-Julio-Ramos (PTT-20261113-WA0009.opus, Screenshot_20261110-213318_WhatsApp.jpg); B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt)
- "de este chat ni siquiera whatsapp": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "de extremo a extremo nadie fuera": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "de la 40 y 7 me": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "de la c 2 m 5": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "destino 000 0000001 0 01 entidad": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "destino caja sur fecha y hora": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "dicen que el proximo es otro": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "diciendo que les diga esto ahi": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "diga esto ahi esta el chofer": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "el chofer de la c 2": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "el proximo es otro ponganse en": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "en la pista por no ponerse": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "en linea companeros por favor haganlo": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "en linea dicen que el proximo": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "entidad destino caja sur fecha y": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "es otro ponganse en linea companeros": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "escucharlos toca para obtener mas informacion": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "esta constancia como sustento de tu": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "esta el chofer de la c": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "estan cifrados de extremo a extremo": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "estan diciendo que les diga esto": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "este chat ni siquiera whatsapp puede": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "esto ahi esta el chofer de": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "exitosa s 140 00 para r": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "extremo a extremo nadie fuera de": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "extremo nadie fuera de este chat": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "fecha y hora 16 n0v 2026": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "fuera de este chat ni siquiera": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "guarda esta constancia como sustento de": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "inicio guarda esta constancia como sustento": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "ir al inicio guarda esta constancia": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "itransferencia exitosa s 140 00 para": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "l 64 billeterasur itransferencia exitosa s": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "la 40 y 7 me estan": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "la c 2 m 5 1": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "la cuota del dia o te": A-Julio-Ramos (PTT-20261113-WA0009.opus, Screenshot_20261110-213318_WhatsApp.jpg); B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt)
- "la pista por no ponerse en": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "las llamadas estan cifrados de extremo": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "leerlos ni escucharlos toca para obtener": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "les diga esto ahi esta el": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "linea dicen que el proximo es": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "llamadas estan cifrados de extremo a": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "los mensajes y las llamadas estan": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "los que no se alinean linea": B-Carlos-Huaman (VID-20261120-WA0003.mp4); C-Pedro-Salas (VID-20261120-WA0014.mp4)
- "m 5 1 9 tirado en": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "m cuenta destino 000 0000001 0": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "me estan diciendo que les diga": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "mensaje pago compartir ir al inicio": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg)
- "mensajes y las llamadas estan cifrados": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "nadie fuera de este chat ni": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "ni escucharlos toca para obtener mas": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "ni siquiera whatsapp puede leerlos ni": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "no ponerse en linea dicen que": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "no se alinean linea 47 que": B-Carlos-Huaman (VID-20261120-WA0003.mp4); C-Pedro-Salas (VID-20261120-WA0014.mp4)
- "otro ponganse en linea companeros por": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "pagame la cuota del dia o": A-Julio-Ramos (Screenshot_20261110-213318_WhatsApp.jpg); B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt)
- "pago compartir ir al inicio guarda": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg)
- "para r q m cuenta destino": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "pista por no ponerse en linea": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "ponerse en linea dicen que el": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "ponganse en linea companeros por favor": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "por no ponerse en linea dicen": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "proximo es otro ponganse en linea": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "puede leerlos ni escucharlos toca para": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "q m cuenta destino 000 0000001": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "que el proximo es otro ponganse": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "que les diga esto ahi esta": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "que no se alinean linea 47": B-Carlos-Huaman (VID-20261120-WA0003.mp4); C-Pedro-Salas (VID-20261120-WA0014.mp4)
- "quedan los que no se alinean": B-Carlos-Huaman (VID-20261120-WA0003.mp4); C-Pedro-Salas (VID-20261120-WA0014.mp4)
- "r q m cuenta destino 000": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg); C-Pedro-Salas (Screenshot_20261129-090811_BilleteraSur.jpg); G-Victor-Palacios-Gerencia (Screenshot_20261117-101544_BilleteraSur.jpg)
- "s 140 00 para r q": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg, Screenshot_20261123-091045_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "se alinean linea 47 que ustedes": B-Carlos-Huaman (VID-20261120-WA0003.mp4); C-Pedro-Salas (VID-20261120-WA0014.mp4)
- "siquiera whatsapp puede leerlos ni escucharlos": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "sur fecha y hora 16 n0v": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "tirado en la pista por no": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "whatsapp puede leerlos ni escucharlos toca": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)
- "y 7 me estan diciendo que": A-Julio-Ramos (PTT-20261125-WA0021.opus); C-Pedro-Salas (PTT-20261125-WA0019.opus)
- "y hora 16 n0v 2026 09": A-Julio-Ramos (Screenshot_20261116-090212_BilleteraSur.jpg); B-Carlos-Huaman (Screenshot_20261116-093021_BilleteraSur.jpg)
- "y las llamadas estan cifrados de": B-Carlos-Huaman (Chat de WhatsApp con +51 947 000 221.txt); D-Luis-Quispe (Chat de WhatsApp con +51 947 000 441.txt); G-Victor-Palacios-Gerencia (Chat de WhatsApp con +51 947 000 501.txt)

## Transcripciones (Whisper local)

| Archivo | Confianza media | Texto |
|---|---|---|
| `Caso-Linea47/A-Julio-Ramos/PTT-20261109-WA0004.opus` | -0.31 | Oye, escúchame bien, compadre, porque no te lo voy a repetir, te voy a hablar el flaco de los malditos del puente, ya sabemos que manejas la T3Z847 de la línea 47 y que sales a las 5 de la mañana, desde hoy estás en nuestro padrón, 500 soles de inscripción y después 20 soles diarios por carro, cada lunes me deposita 140 sin falta, de cuenta te la paso por acá, y no te pases de vivo, causad, porque |
| `Caso-Linea47/A-Julio-Ramos/PTT-20261113-WA0009.opus` | -0.33 | oye porio, ya paso el lunes si no veo nada, te estuvimos siguiendo del mercado al puente con tu cobrador y todo, escucha bien, parame la cuota del día o te matamos, no me harías ir a buscarte |
| `Caso-Linea47/A-Julio-Ramos/PTT-20261125-WA0021.opus` | -0.26 | compañeros de la 40 y 7 me están diciendo que les diga esto ahí está el chofer de la c 2 m 5 1 9 tirado en la pista por no ponerse en línea dicen que el próximo es otro pónganse en línea compañeros por favor háganlo |
| `Caso-Linea47/A-Julio-Ramos/Voz 002.m4a` | -0.17 | Ya lo grabo para que quede. Hoy 19 de noviembre, aparte de los malditos, en la curva hay que pagar cinco soles por pasada a los de la curva, la gente del tiro. Ahí se para un chivolo todo el día, con un cuaderno y anota las placas. Hoy pare tres pasadas en efectivo, quince soles. Aquí en comas ya nadie se salva. |
| `Caso-Linea47/B-Carlos-Huaman/PTT-20261111-WA0007.opus` | -0.26 | Ya Carlos, presta atención, la cuenta te la mande por escrito, la de la caja sur, la que termina en 01, 140 cada lunes y me mandas la captura. |
| `Caso-Linea47/B-Carlos-Huaman/VID-20261120-WA0003.mp4` | -0.44 | Así quedan los que no se alinean. Línea 47 que ustedes siguen. |
| `Caso-Linea47/B-Carlos-Huaman/Voz 003.m4a` | -0.20 | Son las dos y media de la mañana, lunes 23 de noviembre, llega la cochera del terminal y en la puerta habían dejado una nota, dice último aviso que nos salnemos con los malditos del puente, porque el próximo muerto es de nosotros, ya le tome foto, mañana le aviso al dueño, tengo miedo por mi hija. |
| `Caso-Linea47/C-Pedro-Salas/PTT-20261122-WA0005.opus` | -0.29 | Oel, chofer del cúster, ya viste el vídeo, así quedó la doce por no hacer caso, si no depositas el viernes, te matamos, tú eres el siguiente. |
| `Caso-Linea47/C-Pedro-Salas/PTT-20261125-WA0019.opus` | -0.26 | compañeros de la 40 y 7 me están diciendo que les diga esto ahí está el chofer de la c 2 m 5 1 9 tirado en la pista por no ponerse en línea dicen que el próximo es otro pónganse en línea compañeros por favor háganlo |
| `Caso-Linea47/C-Pedro-Salas/VID-20261120-WA0014.mp4` | -0.44 | Así quedan los que no se alinean. Línea 47 que ustedes siguen. |
| `Caso-Linea47/C-Pedro-Salas/Voz 006.m4a` | -0.17 | jueves 26 de noviembre siete y cuarto de la mañana a las seis y cuarenta entre el paradero mercado y del puente dos tipos en una moto le dispararon a mi carro me reventaron el para brisas gracias a dios no me dieron el audio de ayer el del compañero carlos lo mandaron al grupo de choferes todos lo recibimos ya no sé qué hace |
| `Caso-Linea47/D-Luis-Quispe/PTT-20261114-WA0003.opus` | -0.23 | habla del tiro causa los de la curva no estamos juzgando cinco mil soles por única vez y cinco soles por pasada en la curva ya que mande la cuenta tienes hasta el lunes o te matamos |
| `Caso-Linea47/D-Luis-Quispe/Voz 001.m4a` | -0.27 | jueves 19 de noviembre ya no voy a salir a trabajar me mandaron foto de mi casa tengo miedo por mis hijos le voy a dejar la combi al dueño que Dios los cuide |
| `Caso-Linea47/E-Marco-Torres/PTT-20261120-WA0002.opus` | -0.92 | No, no, no, no, no, no, no, no. |
| `Caso-Linea47/E-Marco-Torres/Voz 007.m4a` | -0.27 | Sábado 21 de noviembre me volvieron a llamar de un número privado, me dijeron si no pagas ya sabes, yo no tengo plata, soy cobrador, ganó 40 soles al día, aquí en comas todos estamos igual. |
| `Caso-Linea47/E-Marco-Torres/Voz 008.m4a` | -0.27 | domingo 22 de noviembre hoy mataron a mi hijo kevin al aspocho de la noche saliendo del instituto tenida 19 años me ha vidan escrito que sabían dónde estudiaba yo no pagué que esto quede grabado |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/PTT-20261115-WA0006.opus` | -0.27 | Señor Victor buenas noches le hablan los tiburones del cono. Usted tiene 18 unidades y su oficina está al costado de la cochera. Todos sabemos. No pedimos dos veces. 30.000 de inscripción. Ya le mandé el código para que pare, si no matamos a sus choferes. |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Voz 004.m4a` | -0.28 | Sábado 21, ayer viernes a las 5 y 50 de la tarde quemaron la unidad 12 entre el mercado y el puente, hecho fe se salvó porque bajó corriendo con los pasajeros, el martes 17 les paramos 5 mil soles a los tiburones y aún así nos quemaron el bus, ya no sé a quién pagarle, son varios de los grupos. |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Voz 005.m4a` | -0.29 | miércoles 25 hoy ha dado una de la tarde mataron a carlos nuestro chofer fue en plena panamericana entre el hospital y la fábrica dos tipos en moto él había parado el lunes su familia está destrozada vamos a parar el servicio |
| `Nuevos/A-Julio-Ramos/PTT-20261127-WA0003.opus` | -0.40 | Bueno, Julio, escucha, desde diciembre son 25 soles diarios por carro cada lunes, como siempre, el que no paga se muere, así ya es esto. |

## Texto leído por OCR

| Archivo | Texto |
|---|---|
| `Caso-Linea47/A-Julio-Ramos/IMG-20261111-WA0016.jpg` | COLLIQUE-CERCADO | 47 | T3Z-847 | SYNTHETICTEST |
| `Caso-Linea47/A-Julio-Ramos/IMG-20261118-WA0011.jpg` | PADRONLINEA47 | Semanadel16denoviembre | AL DiA | T3Z-847 | C2M-519 | A5K-118 | F2P-930 | H4T-271 | DEBEN | B7Q-302 | D8R-664 | K9L-204 | ELQUENOFIGURAENELPADRONYASABE. | LOSMALDITOSDELPUENTE | SYNTHETIC TEST |
| `Caso-Linea47/A-Julio-Ramos/Screenshot_20261110-213318_WhatsApp.jpg` | 21:33 | 4G .=l 5 | 57% | +51947000111 | en linea | HOY | Julio, soy el Flaco. Ya escuchaste el | audio? | 21:02 | Quién eres? Yo no tengo plata 21:05 v | Te lo digo clarito: 20 soles diarios por | carro | 21:08 | 140 cada lunes | 21:08 | Pagame la cuota del dia, o te matamos | cuando estés conduciendo | 21:08 | Cuenta Caja Sur 000-0000001-0-01 | 21:10 | Titular R.Q.M. 21:10 | Me mandas la captura del deposito | 21:11 | Atte. Los Malditos del Puente | 21:11 | Ya, ya entendi | 21:30VV | SYNTHETICT |
| `Caso-Linea47/A-Julio-Ramos/Screenshot_20261116-090212_BilleteraSur.jpg` | 09:02 | 4G .=l 64% | BilleteraSur | iTransferencia exitosa! | S/140.00 | Para R*** Q*** M*** | Cuenta destino | 000-0000001-0-01 | Entidad destino | Caja Sur | Fecha y hora | 16 n0v.2026· 09:02 a.m. | N.°de operacion | 04829157 | Cuenta de origen | Ahorros ****4417 | Mensaje | pago | Compartir | Ir al inicio | Guarda esta constancia como sustento de tu operacion. | SYNTHETICTEST |
| `Caso-Linea47/A-Julio-Ramos/Screenshot_20261123-091045_BilleteraSur.jpg` | 09:10 | 4G .=l 64% | BilleteraSur | iTransferencia exitosa! | S/140.00 | Para R*** Q*** M*** | Cuenta destino | 000-0000001-0-01 | Entidad destino | Caja Sur | Fecha y hora | 23 n0v.2026·09:10 a.m. | N.°de operacion | 04913382 | Cuenta de origen | Ahorros ****4417 | Mensaje | pago | Compartir | Ir al inicio | Guarda esta constancia como sustento de tu operacion. | SYNTHETICTEST |
| `Caso-Linea47/B-Carlos-Huaman/20261123_021455.jpg` | ULTIMO AVISO | LINEA Y7 | SE ALTNEAN CON LOS | MALDITOS DEL PUENTE | O ELPROXIMO MUERTO | ES DEUSTEDES | INSERIPSION SO MIL | LLAMEN AL 947000188 | NO SE ACAN LOS VALIENTES | SYNTHETIC TEST |
| `Caso-Linea47/B-Carlos-Huaman/IMG-20261119-WA0022.jpg` | SYNTHETICTEST |
| `Caso-Linea47/B-Carlos-Huaman/IMG-20261120-WA0004.jpg` | SYNTHETICTEST |
| `Caso-Linea47/B-Carlos-Huaman/IMG-20261121-WA0009.jpg` | COLLIQUE-CERCADO | LiNEA47 | 47 | B7Q-302 | SYNTHETICTEST |
| `Caso-Linea47/B-Carlos-Huaman/Screenshot_20261116-093021_BilleteraSur.jpg` | 09:30 | 4G .=l 64% | BilleteraSur | iTransferencia exitosa! | S/140.00 | Para R*** Q*** M*** | Cuenta destino | 000-0000001-0-01 | Entidad destino | Caja Sur | Fecha y hora | 16 n0v.2026·09:30 a.m. | N.°de operacion | 04829744 | Cuenta de origen | Ahorros ****2290 | Mensaje | pago | Compartir | Ir al inicio | Guarda esta constancia como sustento de tu operacion. | SYNTHETICTEST |
| `Caso-Linea47/B-Carlos-Huaman/Screenshot_20261123-094410_BilleteraSur.jpg` | SYNTHETIC TEST |
| `Caso-Linea47/C-Pedro-Salas/20261125_133512.jpg` | COLLIQUE-CERCADO | 47 | PELIGRO | PELIGRO | PELIGRO | PELIGRO | PELIGRO PELIGRO | PELIGRO | PELIGRO | PELIGRO | PELIGRO | PERO | C2M-519 | PELIGRO PELIGRO | SYNTHETIC TEST |
| `Caso-Linea47/C-Pedro-Salas/20261126_064210.jpg` | COLLIQUE-CERCADO | LiNEA 47 | 47 | PERII | B7Q-302 | SYNTHETIC TEST |
| `Caso-Linea47/C-Pedro-Salas/20261126_064305.jpg` | SYNTHETIC TEST |
| `Caso-Linea47/C-Pedro-Salas/IMG-20261120-WA0015.jpg` | SYNTHETICTEST |
| `Caso-Linea47/C-Pedro-Salas/Screenshot_20261121-200133_WhatsApp.jpg` | 20:01 | 4G .=l 5 | 57% | +51947000331 | en linea | AYER | 18:31 | 0:15 | 18:31 | HOY | Mira lo que le paso a la 12 | 19:55 | 300 soles todos los viernes | 19:56 | Si no depositas el viernes, te matamos | 19:56 | Dep0sita al 000-0000007-0-01 | 19:56 | Ya vi, no me hagan nada | 20:00W | SYNTHETIC TEST | Mensaje |
| `Caso-Linea47/D-Luis-Quispe/IMG-20261115-WA0012.jpg` | YNTHETICTES |
| `Caso-Linea47/D-Luis-Quispe/Screenshot_20261112-184510_WhatsApp.jpg` | 18:45 | 4G .l 5 | 57% | +51947000441 | en linea | HOY | Chofer de la D8R-664 | 18:30 | Habla el Tio, de los de la Curva 18:31 | 5 mil soles por unica vez y 5 soles por | pasada en la curva | 18:31 | Cuenta:000-0000009-0-09 | 18:33 | Si no pagas, te esperamos entre el | Colegio y el Grifo y te matamos | 18:34 | Quien te dio mi numero? | 18:44 V | SYNTHETIC TEST | Mensaje |
| `Caso-Linea47/E-Marco-Torres/Screenshot_20261118-221402_WhatsApp.jpg` | 22:14 | 4G .l 5 | 57% | +51947000223 | ult.vezhoyalas22:06 | HOY | Cobrador de la T3Z-847 | 22:02 | Sabemos en qué instituto estudia tu hijo | Kevin | 22:03 | Sale a las 8 de la noche no? | 22:03 | Dile a tu chofer que se ponga al dia y tu | pagas tu parte, 10 soles diarios | 22:05 | Paga hoy o lo matamos 22:05 | No metan a mi hijo en esto por favor | 22:13 | SYNTHETIC TEST | Mensaje |
| `Caso-Linea47/E-Marco-Torres/Screenshot_20261123-071533_WhatsApp.jpg` | 07:15 | 4G .l 5 | 57% | +51947000 223 | ult.vez hoyalas 06:59 | HOY | Te advertimos. 06:58 | Los que siguen sin pagar ya saben | 06:58 | Asesinos. Mataron a mi hijo | 07:14V | SYNTHETIC TEST | Mensaje |
| `Caso-Linea47/E-Marco-Torres/recorte_amenaza.jpg` | Ya sabemos a qué hora sale tu hijo | No te hagas el valiente | SYNTHETICTEST |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/20261114_080512.jpg` | SENORViCTORPALACIOS | GERENTEDELAEMPRESADETRANSPORTESLiNEA47 | Por medio de la presente le comunicamos que su empresa | ha sido INSCRITAennuestro padron. | INSCRIPCION:S/3O,OOO.OO（TREINTAMILSOLES) | GRATIFICACIONDE DICIEMBRE:S/25OPORUNIDAD | Sabemos que tienen 18 unidades y donde guardan sus carros. | Si hacen caso omiso a nuestras exigencias empezaremos | a quemar sus unidades y a matar a sus choferes. | No llamen a la policia, nosotros nos enteramos. | COMUNiQUESEAL947000501 HASTA ELLUNES. | A |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/20261121_071022.jpg` | SYNTHETIC TEST |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/IMG-20261115-WA0007.jpg` | Escaneaparapagar | Paga con BilleteraSur desde cualquierbanco | R.Q.M. | 947000300 | Monto libre.Comparte este codigo para recibir pagos | SYNTHETIC TEST | SYNTHETIC TEST |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Screenshot_20261117-101544_BilleteraSur.jpg` | 10:15 | 4G .l 64% | BilleteraSur | iTransferencia exitosa! | S/ 5,000.00 | Para R***Q*** M*** | Cuenta destino | 000-0000001-0-01 | Entidad destino | Caja Sur | Fecha y hora | 17 nov.2026 :10:15 a.m. | N.°de operacion | 04861205 | Cuenta de origen | Cta. empresa | ****8806 | Mensaje | pago acordado | Compartir | Ir al inicio | Guarda esta constancia como sustento de tu operacion. | SYNTHETICTEST |
| `Nuevos/C-Pedro-Salas/Screenshot_20261129-090811_BilleteraSur.jpg` | 09:08 | 4G .l 64% | BilleteraSur | iTransferencia exitosa! | S/ 300.00 | Para R*** Q*** M*** | Cuenta destino | 000-0000001-0-01 | Entidad destino | Caja Sur | Fecha y hora | 29 n0v.2026 ·09:08 a.m. | N.°de operacion | 05011774 | Cuenta de origen | Ahorros | ****5531 | Mensaje | pago | Compartir | Ir al inicio | Guarda esta constancia como sustento de tu operacion. | SYNTHETICTEST |
| `Nuevos/G-Victor-Palacios-Gerencia/Screenshot_20261128-110230_WhatsApp.jpg` | 11:02 | 4G .l 5 | 57% | +51947000502 | en linea | HOY | Senor Victor 10:48 | Gratificacion de diciembre: 250 soles | por unidad | 10:48 | 18 unidades son 4,500 soles | 610:49 | A la misma cuenta de siempre, hasta el | 5 de diciembre | 10:50 | Si no, matamos a otro chofer 10:50 | Ya no podemos, nos quemaron un bus y | mataron a un chofer | 11:01W | SYNTHETIC TEST | Mensaje |

## Revisión del 2 de diciembre

Archivos cambiados (ver `RESPUESTAS-ESPERADAS.md`, sección "Cambios del 2 de diciembre") y comprobaciones hechas después del cambio, con RapidOCR local.

| Archivo | Cambio | Comprobación |
|---|---|---|
| `Caso-Linea47/A-Julio-Ramos/IMG-20261111-WA0016.jpg` | Logotipo de la marca del vehículo difuminado | Placa T3Z-847 leída; marcas legibles: ninguna (además, revisión visual) |
| `Caso-Linea47/B-Carlos-Huaman/IMG-20261121-WA0009.jpg` | Logotipo de la marca del vehículo difuminado | Placa B7Q-302 leída; marcas legibles: ninguna (además, revisión visual) |
| `Caso-Linea47/C-Pedro-Salas/20261125_133512.jpg` | Logotipo de la marca del vehículo difuminado | Placa C2M-519 leída; marcas legibles: ninguna (además, revisión visual) |
| `Caso-Linea47/C-Pedro-Salas/20261126_064210.jpg` | Logotipo de la marca del vehículo difuminado | Placa B7Q-302 leída; marcas legibles: ninguna (además, revisión visual) |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Acta-reunion-choferes-2026-11-26.pdf` | Paraderos de cada hecho, fecha interna 26/11 (Lima), líneas ajustadas al ancho | Texto extraído contiene 3/3 frases de lugar; CreationDate D:20261126203000-05'00' |
| `Caso-Linea47/G-Victor-Palacios-Gerencia/Chat de WhatsApp con +51 947 000 501.txt` | Línea del audio del 15/11 19:05 | El audio `PTT-20261115-WA0006.opus` (15/11 19:05) ya tiene su línea en el chat |
| `Intercambio/Indicadores-Linea12.md` | Hash señuelo con aspecto real | No coincide con ningún archivo del caso |

### Actualización: amenazas de muerte explícitas

Se regeneraron solo 15 archivos (3 chats, 5 capturas, la carta de la Gerencia y 6 audios); los demás son idénticos byte a byte. Todo se volvió a verificar con el control de calidad completo de arriba (OCR y transcripción locales): **0 fallas**. Los audios nuevos se transcribieron con las frases esperadas ("te matamos", "matamos a sus choferes", "el que no paga se muere"); varios necesitaron 2 o 3 intentos de generación.

- **Frases repetidas entre carpetas:** además de lo plantado (cuenta compartida, archivos idénticos) y los textos fijos de la interfaz, solo se repite la frase plantada "págame la cuota del día, o te matamos" entre A y B. No apareció ningún vínculo nuevo no previsto.
- **ZIP:** 53 archivos en los 3 paquetes; 0 diferencias de hash o de hora de Lima con `manifiesto.csv`; carpeta vacía `F-Nuevo-Ingreso/` presente.
- **Plan B:** 49 archivos, 0 `.opus`; el audio del grupo sigue idéntico en A y C (sí, `9b4b7226d638…`).
- **Archivos idénticos plantados:** el video y la foto del bus quemado (B y C) y el audio del grupo (A y C) no se tocaron.
