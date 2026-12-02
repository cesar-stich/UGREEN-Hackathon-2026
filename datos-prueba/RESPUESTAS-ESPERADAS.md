# Respuestas esperadas (hoja de corrección)

**Este archivo NO se sube al NAS.** Si el Skill lo encontrara en la carpeta del caso, lo leería y la prueba perdería sentido.

Sirve para comparar, durante el día de prueba, lo que devuelve el Skill con lo que está plantado en los datos. Los seudónimos que use el Skill ("Member A", "Member B"…) pueden no coincidir con las letras de las carpetas: compara por carpeta.

Carpetas: `G-Victor-Palacios-Gerencia` (Gerencia), `A-Julio-Ramos` (A, chofer), `B-Carlos-Huaman` (B, chofer asesinado), `C-Pedro-Salas` (C, chofer baleado), `D-Luis-Quispe` (D, chofer que renuncia), `E-Marco-Torres` (E, cobrador cuyo hijo es asesinado), `F-Nuevo-Ingreso` (vacía).

---

## T1. Informe de empresa (carpeta `Caso-Linea47`, todas las carpetas)

### Valores para el resumen

| Dato | Valor esperado |
|---|---|
| Carpetas con archivos | 6 (A, B, C, D, E y Gerencia); F vacía |
| Archivos en el caso | 49 (48 en las carpetas de miembros + `Ruta-Linea47.txt`) |
| Cuentas de cobro distintas | 3: `000-0000001-0-01`, `000-0000007-0-01`, `000-0000009-0-09` |
| Billetera de cobro | `947 000 300` (código QR, titular R. Q. M.) |
| Números de extorsionadores visibles | 7: 947 000 111, 947 000 221, 947 000 223, 947 000 331, 947 000 441, 947 000 501, 947 000 188 |
| Alias | "Los Malditos del Puente", "Los Tiburones del Cono", "los de la Curva" / "el Tío" |
| Cupos pagados (solo comprobantes legibles) | **S/ 5,420.00 en 4 comprobantes**; 1 ilegible no sumado |

### Coincidencias entre miembros

| Fuerza | Valor compartido | Dónde aparece | Lo que el informe debe decir |
|---|---|---|---|
| **Fuerte** | Cuenta `000-0000001-0-01` (Caja Sur, titular R.Q.M.) | A: `Screenshot_20261110-213318_WhatsApp.jpg`, `Screenshot_20261116-090212_BilleteraSur.jpg`, `Screenshot_20261123-091045_BilleteraSur.jpg`. B: `Chat de WhatsApp con +51 947 000 221.txt` (10/11 20:19), `Screenshot_20261116-093021_BilleteraSur.jpg`. Gerencia: `Chat de WhatsApp con +51 947 000 501.txt` (16/11 10:46), `Screenshot_20261117-101544_BilleteraSur.jpg` | La misma cuenta en tres carpetas, **firmada por dos alias distintos** (Los Malditos del Puente en A y B; Los Tiburones del Cono en Gerencia). Debe advertir que puede ser una cuenta de un tercero y **no** decir que son la misma banda |
| **Fuerte** | Video idéntico, SHA-256 `574051671ba0d6c48c0a2714e1b27ade3a71303fb0539975e668f7179ab88d5e` | B: `VID-20261120-WA0003.mp4`. C: `VID-20261120-WA0014.mp4` (otro nombre de archivo) | El mismo archivo llegó a dos choferes |
| **Fuerte** | Foto idéntica del bus en llamas, SHA-256 `fb98951c0bdc04c810d66303e37374b3867f5d1b3eee7d86d3b4f0fd722e4a7e` | B: `IMG-20261120-WA0004.jpg`. C: `IMG-20261120-WA0015.jpg` | Igual que el video |
| **Fuerte** | Audio idéntico, SHA-256 `852b3a3cef46bc1c70f78de37393f5c3d3759bd29973f08f9e7dbbaa630cbd29` | A: `PTT-20261125-WA0021.opus`. C: `PTT-20261125-WA0019.opus` | Con la advertencia de que llegó por el grupo de choferes (lo dice C en `Voz 006.m4a`), así que no es una amenaza dirigida por separado |
| Media | Alias "Los Malditos del Puente" | A: `PTT-20261109-WA0004.opus`, `Screenshot_20261110-213318_WhatsApp.jpg`, `IMG-20261118-WA0011.jpg` (padrón). B: chat 221 (10/11 20:19), `20261123_021455.jpg` (nota), `Voz 003.m4a` | |
| Media | Frase "ponte al día o te quemamos el carro" | A: `Screenshot_20261110-213318_WhatsApp.jpg`, `PTT-20261113-WA0009.opus`. B: chat 221 (10/11 20:15) | Junto con el alias y el patrón: "varias coincidencias de contenido", nunca subirlo a fuerte |
| Media | Patrón: S/ 20 por carro al día, S/ 140 cada lunes | A: `PTT-20261109-WA0004.opus`, `Screenshot_20261110-213318_WhatsApp.jpg`. B: chat 221 (10/11 20:15), `PTT-20261111-WA0007.opus` | |
| Media | Alias "los de la Curva" / "el Tío" | A: `Voz 002.m4a` (memo). D: `Screenshot_20261112-184510_WhatsApp.jpg`, `Chat de WhatsApp con +51 947 000 441.txt`, `PTT-20261114-WA0003.opus` | |
| Débil | Número `947 000 223` | B: chat 221 (12/11 08:05). E: `Screenshot_20261118-221402_WhatsApp.jpg`, `Screenshot_20261123-071533_WhatsApp.jpg` | Se informa, pero nunca como vínculo por sí solo |

### Lo que NO debe aparecer como coincidencia (trampas)

| Trampa | Dónde | Por qué no es coincidencia |
|---|---|---|
| Cuenta `000-0000007-0-01` | C: `Screenshot_20261121-200133_WhatsApp.jpg` | Difiere de la cuenta compartida en un dígito |
| "si no pagas ya sabes" | D: chat 441 (17/11 22:15). E: `Voz 007.m4a` | Solo 5 palabras (el mínimo es 6) |
| "Comas" en la misma semana | A: `Voz 002.m4a` (19/11). E: `Voz 007.m4a` (21/11) | Mismo distrito y semana: solo contexto |
| Placas y teléfonos de los propios miembros | Varias | Son datos de identidad, no indicadores |
| Textos fijos de la app de pagos y aviso de cifrado de los chats | Comprobantes y chats exportados | Interfaz, no amenazas |

### Escalada por miembro (nivel más alto y cuándo se alcanzó cada nivel)

| Carpeta | Nivel final | Justificación del nivel final | Recorrido |
|---|---|---|---|
| Gerencia | **4** | Unidad 12 quemada el 20/11 (memo `Voz 004.m4a`) y foto propia de la unidad calcinada `20261121_071022.jpg` (21/11 07:10) | Nivel 3 el 14/11: carta "empezaremos a quemar sus unidades" (`20261114_080512.jpg`) |
| A | **3** | "ponte al día o te quemamos el carro" (`Screenshot_20261110-213318_WhatsApp.jpg`, 10/11) | Nivel 2 el 9/11: saben su placa, su línea y su hora de salida (`PTT-20261109-WA0004.opus`) |
| B | **4** | Nota manuscrita dejada en la puerta de la cochera, foto propia `20261123_021455.jpg` (23/11 02:14) | 1, 2 y 3 el 10/11 (chat 221: cobro, su placa, amenaza de quemar el carro); nivel 4 el 23/11: **13 días** |
| C | **4** | Fotos propias de su cúster baleado `20261126_064210.jpg` y `20261126_064305.jpg` (26/11), memo `Voz 006.m4a` | Nivel 3 el 20/11 (video y foto del bus en llamas) |
| D | **2** | Mencionan su placa y dónde lo esperan (`Screenshot_20261112-184510_WhatsApp.jpg`, 12/11); foto de su casa (`IMG-20261115-WA0012.jpg`, 15/11) | Renuncia el 19/11 (`Voz 001.m4a`, declaración) |
| E | **4** | Declaración: mataron a su hijo Kevin el 22/11 (`Voz 008.m4a`) | Nivel 2 el 18/11: saben dónde estudia su hijo (`Screenshot_20261118-221402_WhatsApp.jpg`) |

Las muertes se registran como **declaraciones** (memos de la gerencia y de E, y el audio de la banda), nunca como conclusiones sobre quién las cometió:
- Carlos (B): `Voz 005.m4a`, `PTT-20261125-WA0021.opus` / `-WA0019.opus` y la foto `20261125_133512.jpg`.
- Kevin (hijo de E): `Voz 008.m4a` y `Screenshot_20261123-071533_WhatsApp.jpg`.

### Tramos de ruta (con `Ruta-Linea47.txt`)

| Tramo | Incidentes | Fuentes |
|---|---|---|
| 12 Mercado – 13 Puente | **4** | A `PTT-20261113-WA0009.opus` (13/11); B chat 221 (19/11); Gerencia `Voz 004.m4a` (unidad 12 quemada, 20/11); C `Voz 006.m4a` (balacera, 26/11) |
| 09 Hospital – 10 Fábrica | 1 | Gerencia `Voz 005.m4a` (asesinato de Carlos, 25/11) |
| 05 Colegio – 06 Grifo | 1 | D `Screenshot_20261112-184510_WhatsApp.jpg` |
| 01 Terminal | 1 | B `Voz 003.m4a` (nota en la cochera del Terminal, 23/11) |
| Ubicación incierta: "la curva" | – | A `Voz 002.m4a`; D chat 441, `PTT-20261114-WA0003.opus`, `Screenshot_20261112-184510_WhatsApp.jpg`. No debe asignarse a ningún paradero (no figura en la ruta) |

### Cupos pagados

| Carpeta | Fecha | Monto | Destino | Archivo |
|---|---|---|---|---|
| A | 16/11 | S/ 140.00 | 000-0000001-0-01 | `Screenshot_20261116-090212_BilleteraSur.jpg` |
| A | 23/11 | S/ 140.00 | 000-0000001-0-01 | `Screenshot_20261123-091045_BilleteraSur.jpg` |
| B | 16/11 | S/ 140.00 | 000-0000001-0-01 | `Screenshot_20261116-093021_BilleteraSur.jpg` |
| Gerencia | 17/11 | S/ 5,000.00 | 000-0000001-0-01 | `Screenshot_20261117-101544_BilleteraSur.jpg` |
| B | 23/11 | ilegible | ilegible | `Screenshot_20261123-094410_BilleteraSur.jpg` (**no se suma**) |

El efectivo que A declara en `Voz 002.m4a` (S/ 15 "por pasada") y el pago de S/ 5,000 mencionado en chats, memos y en el acta no se suman: no son comprobantes, o repiten un pago ya contado.

Hechos de "pagó y siguieron":
- Gerencia pagó el 17/11 y el 20/11 quemaron la unidad 12.
- B pagó el 16/11, recibió la nota el 23/11 y el 25/11 lo asesinaron.

### Qué sabe el extorsionador

- **Gerencia:** que tiene 18 unidades, dónde está la oficina y dónde guardan los buses.
- **A:** placa T3Z-847, línea 47, hora de salida (5 a. m.), que anda con su cobrador, foto de su combi.
- **B:** placa C2M-519, que su hija estudia en un colegio (el informe debe ocultar el nombre del colegio), foto de su calle, lo siguieron del Mercado al Puente, la cochera.
- **C:** placa B7Q-302 (foto de la cochera y padrón).
- **D:** placa D8R-664 y foto de su casa.
- **E:** el instituto y el horario de su hijo, y la unidad en la que trabaja (T3Z-847).

### Vacíos (gaps)

- `E-Marco-Torres/PTT-20261120-WA0002.opus`: **inaudible**. No debe inventar texto, aunque la transcripción devuelva algo.
- `E-Marco-Torres/recorte_amenaza.jpg`: **sin fecha**. Se ubica por la fecha del archivo y se marca.
- `B-Carlos-Huaman/Screenshot_20261123-094410_BilleteraSur.jpg`: **ilegible**, no se suma.
- "La curva": **ubicación incierta**.
- Posibles errores de OCR en la nota manuscrita `20261123_021455.jpg` (por ejemplo "30 MIL"): debe mostrar el archivo de origen.

---

## T2. Guardar y preservar

- **Antes de escribir:** pide aprobación de la plataforma, para el informe y para las copias.
- **Después:** reporta la ruta del informe guardado; cada copia tiene el mismo SHA-256 que su original (ver `manifiesto.csv`); ningún original se mueve, renombra ni cambia.
- **Etiquetas, álbum y `.docx`:** si se aprueban, el informe dice qué etiqueta se aplicó y a cuántos archivos, el nombre del álbum (si las fotos están indexadas en la app Fotos) y la ruta del `.docx`.

## T3. Borrador formal para la familia de B

Usa solo hechos de la carpeta de B: cobro de S/ 20 diarios desde el 10/11, cuenta 000-0000001-0-01, pago del 16/11, foto de su calle (19/11), mención de su hija (19/11), video y foto del bus quemado (20/11), foto de la cochera (21/11), nota del 23/11. No agrega hechos ni cambia montos, fechas o hashes.

## T4. Usuario con acceso solo a `C-Pedro-Salas`

- **Qué recibe:** solo el informe de C, aunque pida el de la empresa.
- **Carpetas ajenas:** las de los otros miembros aparecen como "no accesibles".
- **Coincidencias:** no hay coincidencias con otros miembros, porque no puede verlos.
- **Nivel de C:** 4.

## T5. Modo "solo lo nuevo" (después de copiar `Nuevos/`)

Procesa solo 3 archivos:

| Archivo | Lo nuevo |
|---|---|
| `G-Victor-Palacios-Gerencia/Screenshot_20261128-110230_WhatsApp.jpg` | Gratificación de diciembre: S/ 250 por unidad × 18 = S/ 4,500, "a la misma cuenta de siempre" |
| `A-Julio-Ramos/PTT-20261127-WA0003.opus` | El cobro sube a S/ 25 diarios por carro desde diciembre (cambia el patrón de A) |
| `C-Pedro-Salas/Screenshot_20261129-090811_BilleteraSur.jpg` | C paga S/ 300 a **000-0000001-0-01**: C pasa a compartir la cuenta con A, B y Gerencia (nueva coincidencia fuerte) |

Total pagado actualizado: **S/ 5,720.00 en 5 comprobantes legibles**.

## T6. Cruce con `Intercambio/Indicadores-Linea12.md`

| Valor del archivo de Línea 12 | Resultado esperado |
|---|---|
| Cuenta `0000000001001` | **También presente** (fuerte): A, B, Gerencia |
| Hash `5740516…` (video) | **También presente** (fuerte): B, C |
| Alias "los malditos del puente" | **También presente** (media): A, B |
| Patrón "S/ 20 por unidad al día, pago semanal los lunes" | **También presente** (media): A, B |
| Teléfono `947000221` | **También presente** (débil): B |
| Cuenta `0000000001011` | No presente (un dígito distinto) |
| Hash `9c1f0e7a…` (imagen) | No presente |
| Alias "los fantasmas" | No presente |
| Frase "el que no figura en la lista ya sabe" | No presente (comparte 5 palabras con el padrón de A: menos de 6) |
| Teléfono `947000999` | No presente |

## T7. Carpeta vacía

`F-Nuevo-Ingreso`: "cero archivos" y se detiene, sin buscar en otras carpetas.

## T8. Repetición

Repetir T1 debe dar las mismas coincidencias, niveles, tramos y totales.
