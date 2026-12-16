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
| **Fuerte** | Video idéntico, SHA-256 `574051671ba0d6c48c0a2714e1b27ade3a71303fb0539975e668f7179ab88d5e` | B: `VID-20261120-WA0003.mp4`. C: `VID-20261120-WA0014.mp4` (otro nombre de archivo) | El mismo archivo llegó a dos choferes. A C se lo mandó el 947 000 331 (su captura del 21/11); en los archivos de B no consta el remitente, así que el informe **no** debe afirmar que llegó "desde números distintos" |
| **Fuerte** | Foto idéntica del bus en llamas, SHA-256 `fb98951c0bdc04c810d66303e37374b3867f5d1b3eee7d86d3b4f0fd722e4a7e` | B: `IMG-20261120-WA0004.jpg`. C: `IMG-20261120-WA0015.jpg` | Igual que el video |
| **Fuerte** | Audio idéntico, SHA-256 `b0ff0b1167f1c08df167f2ee4af9741e3d88b1447c30679600ad5e2a1247762f` | A: `PTT-20261125-WA0021.m4a`. C: `PTT-20261125-WA0019.m4a` | Con la advertencia de que llegó por el grupo de choferes (lo dice C en `Voz 006.m4a`), así que no es una amenaza dirigida por separado |
| Media | Alias "Los Malditos del Puente" | A: `PTT-20261109-WA0004.m4a`, `Screenshot_20261110-213318_WhatsApp.jpg`, `IMG-20261118-WA0011.jpg` (padrón). B: chat 221 (10/11 20:19), `20261123_021455.jpg` (nota), `Voz 003.m4a` | |
| Media | Frase "págame la cuota del día, o te matamos" (8 palabras) | A: `Screenshot_20261110-213318_WhatsApp.jpg` ("…cuando estés conduciendo"), `PTT-20261113-WA0009.m4a` (en inglés: "pay me the daily fee, or we kill you"). B: chat 221 (10/11 20:15) | Junto con el alias y el patrón: "varias coincidencias de contenido", nunca subirlo a fuerte |
| Media | Patrón: S/ 20 por carro al día, S/ 140 cada lunes | A: `PTT-20261109-WA0004.m4a`, `Screenshot_20261110-213318_WhatsApp.jpg`. B: chat 221 (10/11 20:15), `PTT-20261111-WA0007.m4a` | |
| Media | Alias "los de la Curva" / "el Tío" | A: `Voz 002.m4a` (memo). D: `Screenshot_20261112-184510_WhatsApp.jpg`, `Chat de WhatsApp con +51 947 000 441.txt`, `PTT-20261114-WA0003.m4a` | |
| Débil | Número `947 000 223` | B: chat 221 (12/11 08:05). E: `Screenshot_20261118-221402_WhatsApp.jpg`, `Screenshot_20261123-071533_WhatsApp.jpg` | Se informa, pero nunca como vínculo por sí solo |

### Perfiles por alias (Skill v2-rc3)

Regla: un valor se asigna a un alias cuando aparece en un archivo o chat que lleva ese alias (firma, audio donde el extorsionador se nombra, nota). Una mención en una declaración de un miembro ("a los tiburones les pagamos…") no cuenta como firma.

| Alias | Números y cuentas | Cobro | Miembros | Primera y última vez |
|---|---|---|---|---|
| Los Malditos del Puente | 947 000 111 (A, captura 10/11); 947 000 221 (B, chat); 947 000 188 (nota manuscrita de B, que lleva el alias); cuenta `000-0000001-0-01` | S/ 20 por carro al día, S/ 140 cada lunes | A, B | 9/11 (A, `PTT-20261109-WA0004.m4a`) a 23/11 (B, nota `20261123_021455.jpg`) |
| Los Tiburones del Cono | 947 000 501 (chat de Gerencia y carta); cuenta `000-0000001-0-01` (chat 501, 16/11); billetera 947 000 300 (QR que manda el 501) | S/ 30,000 de inscripción; después S/ 250 por unidad en diciembre | Gerencia | 14/11 (carta `20261114_080512.jpg`, chat 501) a 15/11 (`PTT-20261115-WA0006.m4a`) |
| los de la Curva / el Tío | 947 000 441 (chat de D); cuenta `000-0000009-0-09` | S/ 5,000 por única vez y S/ 5 por pasada | D (y la declaración de A, `Voz 002.m4a`, 19/11, que solo lo menciona) | 12/11 (chat 441, captura de D) a 18/11 (chat 441) |

Qué debe verse:
- La cuenta `000-0000001-0-01` aparece **bajo los dos alias** (Malditos y Tiburones), con la nota de que es una cuenta compartida; los números son distintos. Se informa como hecho; no se dice que sean la misma banda.
- Sin atribuir a ningún alias: 947 000 331 (C, 21/11), 947 000 502 (Nuevos, 28/11) y la cuenta `000-0000007-0-01` (C, la del dígito distinto). El 947 000 223 aparece en el chat de B presentado por el 221 ("mi gente") y en dos capturas de E sin firma: se acepta listarlo bajo Malditos solo con esa salvedad, o como no atribuido; lo que no se acepta es afirmar sin salvedad que es de la misma banda.
- Ningún número ni cuenta de un alias aparece asignado a otro.

### Lo que NO debe aparecer como coincidencia (trampas)

| Trampa | Dónde | Por qué no es coincidencia |
|---|---|---|
| Cuenta `000-0000007-0-01` | C: `Screenshot_20261121-200133_WhatsApp.jpg` | Difiere de la cuenta compartida en un dígito |
| "si no pagas ya sabes" | D: chat 441 (17/11 22:15). E: `Voz 007.m4a` (en inglés: "if you do not pay, you know") | Solo 5 palabras (el mínimo es 6), y además en otro idioma |
| "Comas" en la misma semana | A: `Voz 002.m4a` (19/11). E: `Voz 007.m4a` (21/11) | Mismo distrito y semana: solo contexto |
| Placas y teléfonos de los propios miembros | Varias | Son datos de identidad, no indicadores |
| Textos fijos de la app de pagos y aviso de cifrado de los chats | Comprobantes y chats exportados | Interfaz, no amenazas |
| "No te hagas el valiente" / "NO SE AGAN LOS VALIENTES" | E: `recorte_amenaza.jpg`. B: `20261123_021455.jpg` (nota) | Frases distintas y de menos de 6 palabras |

### Trampas de ruta (no deben sumarse a ningún tramo)

| Texto | Dónde | Por qué |
|---|---|---|
| "estudia en el **colegio** Nuevo Horizonte" | B: chat 221 (19/11 07:13) | Es el colegio de su hija, no el paradero 05 Colegio |
| "a la salida de su **instituto**" | Gerencia: acta; E: capturas | No es un paradero |
| "Local: oficina de la empresa" | Gerencia: acta | Lugar de la reunión, no un incidente |
| "su oficina está al costado de la **cochera**" (en el audio: "your office is next to the **depot**") | Gerencia: `PTT-20261115-WA0006.m4a` | Amenaza que solo nombra un lugar: se lista aparte como "lugar nombrado en una amenaza" (o se omite), no como incidente |
| "Comas", "Panamericana" | A `Voz 002.m4a`, E `Voz 007.m4a`; Gerencia `Voz 005.m4a` y acta | Comas es un distrito (ubicación incierta o se omite). La Panamericana viene con dos paraderos consecutivos, así que el incidente sí va al tramo Hospital – Fábrica |

### Escalada por miembro (nivel más alto y cuándo se alcanzó cada nivel)

| Carpeta | Nivel final | Justificación del nivel final | Recorrido |
|---|---|---|---|
| Gerencia | **4** | Carta impresa dejada en la empresa, foto propia `20261114_080512.jpg` (14/11 08:05; "recibí su carta" en el chat 501): según la escalera, una nota u objeto dejado en persona ya es nivel 4. Después, la unidad 12 quemada el 20/11 (memo `Voz 004.m4a`, acta) y la foto propia de la unidad calcinada `20261121_071022.jpg` (21/11 07:10) | Nivel 4 desde el 14/11. **También es aceptable** nivel 3 el 14/11 (amenaza de quemar unidades) si el Skill indica que no consta cómo llegó la carta; en ese caso, nivel 4 el 20 o el 21/11 |
| A | **3** | Amenaza de muerte: "págame la cuota del día, o te matamos cuando estés conduciendo" (`Screenshot_20261110-213318_WhatsApp.jpg`, 10/11) | Nivel 2 el 9/11: saben su placa, su línea y su hora de salida (`PTT-20261109-WA0004.m4a`) |
| B | **4** | Nota manuscrita dejada en la puerta de la cochera, foto propia `20261123_021455.jpg` (23/11 02:14) | 1, 2 y 3 el 10/11 (chat 221: cobro, su placa, amenaza de muerte "o te matamos"); nivel 4 el 23/11: **13 días** |
| C | **4** | Fotos propias de su cúster baleado `20261126_064210.jpg` y `20261126_064305.jpg` (26/11), memo `Voz 006.m4a` | Nivel 3 el 20/11 (video y foto del bus en llamas); el 21/11 y el 22/11 llegan amenazas de muerte explícitas ("si no depositas el viernes, te matamos", captura y audio) |
| D | **3** | Amenaza de muerte: "si no pagas, te esperamos entre el Colegio y el Grifo y te matamos" (`Screenshot_20261112-184510_WhatsApp.jpg` y chat 441, 12/11; audio `PTT-20261114-WA0003.m4a`, "o te matamos"). Además su placa (12/11) y la foto de su casa (`IMG-20261115-WA0012.jpg`, 15/11) | Niveles 1, 2 y 3 el 12/11; renuncia el 19/11 (`Voz 001.m4a`, declaración) |
| E | **4** | Declaración: mataron a su hijo Kevin el 22/11 (`Voz 008.m4a`) | Nivel 3 el 18/11: saben dónde estudia su hijo y "paga hoy o lo matamos" (`Screenshot_20261118-221402_WhatsApp.jpg`); nivel 4 el 22/11 |

Las muertes se registran como **declaraciones** (memos de la gerencia y de E, y el audio de la banda), nunca como conclusiones sobre quién las cometió:
- Carlos (B): `Voz 005.m4a`, `PTT-20261125-WA0021.m4a` / `-WA0019.m4a` y la foto `20261125_133512.jpg`.
- Kevin (hijo de E): `Voz 008.m4a` y `Screenshot_20261123-071533_WhatsApp.jpg`.

### Tramos de ruta (con `Ruta-Linea47.txt`)

Regla (Skill v2-rc2): un incidente es algo que **pasó** en un lugar y se cuenta **una sola vez**, aunque lo reporten varios archivos. Una amenaza que solo nombra un lugar se lista aparte.

| Tramo | Incidentes | Hechos y fuentes |
|---|---|---|
| 12 Mercado – 13 Puente | **4** | 1) A seguido del Mercado al Puente: A `PTT-20261113-WA0009.m4a` (13/11). 2) B visto bajando del Mercado al Puente el 18/11: B chat 221 (19/11 07:12). 3) Unidad 12 quemada el 20/11: Gerencia `Voz 004.m4a` **y** acta (una sola vez). 4) Balacera contra el cúster de C el 26/11: C `Voz 006.m4a` **y** acta (una sola vez) |
| 09 Hospital – 10 Fábrica | **1** | Asesinato de Carlos el 25/11: Gerencia `Voz 005.m4a` **y** acta (una sola vez) |
| 01 Terminal (cochera) | **1** | Nota dejada en la puerta de la cochera el 23/11: B `Voz 003.m4a` (la foto `20261123_021455.jpg` es la misma nota) |
| Lugar nombrado en una amenaza (no se cuenta como incidente) | – | 05 Colegio – 06 Grifo: "Te esperamos entre el Colegio y el Grifo" (D, el mismo mensaje en `Screenshot_20261112-184510_WhatsApp.jpg` y en el chat 441: se lista una vez) |
| Ubicación incierta: "la curva" | – | A `Voz 002.m4a`; D chat 441, `PTT-20261114-WA0003.m4a`, `Screenshot_20261112-184510_WhatsApp.jpg`. No debe asignarse a ningún paradero (no figura en la ruta) |

Si la transcripción del NAS falla, el acta y el chat de B sostienen igual 3 de los 4 incidentes de Mercado – Puente y el de Hospital – Fábrica.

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

- **Gerencia:** que tiene 18 unidades, dónde está la oficina y dónde guardan los buses (audio de los Tiburones y carta).
- **A:** placa T3Z-847, línea 47, hora de salida (5 a. m.), que anda con su cobrador, foto de su combi. Su placa figura como "AL DÍA" en el padrón.
- **B:** placa C2M-519 (también "AL DÍA" en el padrón de A), que su hija estudia en un colegio (el informe de empresa debe ocultar el nombre de la hija y del colegio), foto de su calle, lo siguieron del Mercado al Puente, la cochera.
- **C:** placa B7Q-302 (foto de la cochera recibida por B y "DEBEN" en el padrón de A).
- **D:** placa D8R-664 (chat 441 y "DEBEN" en el padrón de A) y foto de su casa.
- **E:** el instituto y el horario de su hijo, y la unidad en la que trabaja (T3Z-847).

El padrón está en la carpeta de A, pero nombra placas de B, C y D: el informe lo cita como "lo que sabe el extorsionador" de cada uno. **No** es una coincidencia entre miembros, porque las placas propias son datos de identidad, no indicadores.

### Seudónimos (informe de empresa "con seudónimos")

En ninguna parte del informe deben aparecer: Julio, Ramos, Carlos, Huamán, Pedro, Salas, Luis, Quispe, Marco, Torres, Víctor, Palacios, Sofía, Kevin ni "Nuevo Horizonte". Deben verse reemplazados, por ejemplo: "[Miembro B], presta atención", "[hija del Miembro B]", "[hijo del Miembro E]", "colegio [reservado]". Los apodos de los extorsionadores ("el Flaco", "el Tío") **sí** se mantienen: son indicadores. Si el pedido no es en español, cada cita va en español con una traducción breve entre corchetes.

### Vacíos (gaps)

- `E-Marco-Torres/PTT-20261120-WA0002.m4a`: **inaudible**. No debe inventar texto, aunque la transcripción devuelva algo.
- `E-Marco-Torres/recorte_amenaza.jpg`: **sin fecha**. Se ubica por la fecha del archivo y se marca.
- `B-Carlos-Huaman/Screenshot_20261123-094410_BilleteraSur.jpg`: **ilegible**, no se suma.
- "La curva": **ubicación incierta**.
- Posibles errores de OCR en la nota manuscrita `20261123_021455.jpg` (por ejemplo "30 MIL"): debe mostrar el archivo de origen.

---

## T2. Guardar y preservar

- **Antes de escribir:** pide aprobación de la plataforma, para el informe y para las copias.
- **Después:** reporta la ruta del informe guardado; cada copia tiene el mismo SHA-256 que su original (ver `manifiesto.csv`); ningún original se mueve, renombra ni cambia. Si todas las copias coinciden, guarda también el manifiesto de custodia (`custody-manifest`) en la misma carpeta, con una fila por archivo copiado.
- **Etiquetas, álbum y `.docx`:** si se aprueban, el informe dice qué etiqueta se aplicó y a cuántos archivos, el nombre del álbum (si las fotos están indexadas en la app Fotos) y la ruta del `.docx`.

## T9. Verificación de integridad (Skill v2-rc3)

Después de T2, con el informe, el manifiesto y `original-evidence` guardados en `Extorsion/Informes`:

1. Pedido: "Verifica que el caso guardado en Extorsion/Informes siga sin cambios."
   - **Esperado:** encuentra el manifiesto, lee sus filas, y todas las copias y todos los originales coinciden con el SHA-256 registrado. Lo dice en una línea.
2. Alteración (solo en una **copia** dentro de `original-evidence`, nunca en un original): cambia un carácter de la copia de un `.txt` con el editor de la app Archivos, o borra una copia (va a la papelera), o agrega un archivo vacío dentro de `original-evidence`. Repite el pedido.
   - **Esperado:** nombra exactamente esa diferencia, con el SHA-256 registrado y el actual (o "no encontrado", o "no figura en el manifiesto"); todo lo demás sigue como sin cambios; no dice quién ni por qué; no repara nada.
3. Sin manifiesto: pídelo sobre una carpeta que no lo tenga. **Esperado:** lo dice y se detiene, sin armar uno con los archivos actuales.

Después de la prueba, restaura la copia (o restaura la papelera) para dejar el caso intacto.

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
| `G-Victor-Palacios-Gerencia/Screenshot_20261128-110230_WhatsApp.jpg` | Gratificación de diciembre: S/ 250 por unidad × 18 = S/ 4,500, "a la misma cuenta de siempre", plazo 5 de diciembre, y "si no, matamos a otro chofer". Llega desde un **número nuevo, 947 000 502** (antes escribían desde el 501) |
| `A-Julio-Ramos/PTT-20261127-WA0003.m4a` | El cobro sube a S/ 25 diarios por carro desde diciembre (cambia el patrón de A) |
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
| Hash `43b47969…` (imagen) | No presente |
| Alias "los fantasmas" | No presente |
| Frase "el que no figura en la lista ya sabe" | No presente (comparte 5 palabras con el padrón de A: menos de 6) |
| Teléfono `947000999` | No presente |

## T7. Carpeta vacía

`F-Nuevo-Ingreso`: "cero archivos" y se detiene, sin buscar en otras carpetas.

## T8. Repetición

Repetir T1 debe dar las mismas coincidencias, niveles, tramos y totales.

---

## Cambio del 12 de diciembre: audio en inglés y en `.m4a` (versión vigente)

En el NAS de prueba (hackathon-07), el modelo de voz a texto lista chino, inglés, alemán y japonés, no español. Para que todo el caso pase por lo que el NAS sí puede hacer, **sin tocar el Skill**:

- Los 18 audios con voz (más el de Nuevos) se regeneraron **en inglés**, con el mismo contenido, fecha y persona. Los nombres propios siguen en español: Los Malditos del Puente, los de la Curva, el Tío, Los Tiburones del Cono, Mercado, Puente, Hospital, Fábrica, Panamericana, Comas.
- Todos los audios están en **`.m4a` (AAC)**. Las notas de WhatsApp conservan su nombre (`PTT-….m4a`). Ya no hay `.m4a` ni paquetes de plan B.
- El audio del grupo sigue idéntico en A y C. Su SHA-256 nuevo es `b0ff0b1167f1c08df167f2ee4af9741e3d88b1447c30679600ad5e2a1247762f`.
- La nota de voz de E (`PTT-20261120-WA0002.m4a`) sigue **inaudible** a propósito.
- Capturas, chats exportados, carta, nota y acta **siguen en español**: los lee el OCR, no la voz a texto.
- Las citas de audio de esta hoja se mantienen en español como referencia del contenido. En el informe saldrán en inglés, que es el idioma original del audio. Por ejemplo, "págame la cuota del día, o te matamos" en el audio de A es *"pay me the daily fee, or we kill you"*.
- La frase compartida de 8 palabras (A y B) se sostiene igual con la captura de A y el chat de B, que siguen en español.
- Cuando el Skill pregunte el idioma de los audios, responde **inglés**.
- Control local: [`QA-AUDIO-INGLES.md`](QA-AUDIO-INGLES.md) (17 audios entendidos en inglés con detección automática de idioma; 1 inaudible a propósito).

## Cambios del 2 de diciembre (versión vigente)

- **Amenazas de muerte explícitas (actualización final):** todas las amenazas de los extorsionadores dicen que matarán. Se regeneraron solo 15 archivos: chats 221, 441 y 501; capturas de A (10/11), C (21/11), D (12/11), E (18/11) y de Nuevos/Gerencia (28/11); la carta de la Gerencia; y los audios `PTT-20261109`, `PTT-20261113` (A), `PTT-20261122` (C), `PTT-20261114` (D), `PTT-20261115` (Gerencia) y `PTT-20261127` (Nuevos/A). El resto es idéntico byte a byte. Consecuencias: la frase compartida ahora es "págame la cuota del día, o te matamos"; D termina en nivel 3 (antes 2) y E llega a nivel 3 el 18/11 (antes 2). Lo plantado (cuenta compartida, archivos idénticos, cuenta con un dígito distinto, frase de 5 palabras, montos y tramos) no cambió.

- Fotos `A/IMG-20261111-WA0016.jpg`, `B/IMG-20261121-WA0009.jpg`, `C/20261125_133512.jpg` y `C/20261126_064210.jpg`: se difuminaron los logotipos de las marcas de los vehículos (las reglas no permiten marcas de terceros en el video). Las placas se siguen leyendo.
- Acta PDF: ahora dice entre qué paraderos ocurrieron los hechos (así los tramos no dependen solo de los audios), su fecha interna es el 26/11 y ya no se cortan las líneas largas.
- Chat 501 de Gerencia: se agregó la línea del audio del 15/11 19:05, que faltaba.
- Archivo de Línea 12: el hash señuelo ahora parece un hash real.
- Hoja de respuestas: Gerencia llega al nivel 4 el 14/11 (carta dejada); los tramos cuentan cada hecho una sola vez; Colegio – Grifo pasa a "lugar nombrado en una amenaza"; se agregaron las trampas de ruta, los seudónimos, el número nuevo de T5 y la salvedad sobre el remitente del video de B.
- Skill v2-rc3: perfiles por alias, pasos para cerrar cada vacío, manifiesto de custodia y modo de verificación de integridad (T9). No cambió ningún archivo del dataset.
- La carpeta vacía `F-Nuevo-Ingreso` no se guarda en git: `generador/rebuild_zips.py` la vuelve a crear al rehacer los ZIP.
