# Plan maestro de datos de prueba (Ronda 2)

Documento interno, 1 dic 2026. Define la historia, cada evidencia, las respuestas correctas y cómo se prueba en el NAS. Todo es sintético y marcado como tal.

> **Actualización (2 dic):** el dataset ya está generado en [`datos-prueba/`](../../datos-prueba/LEEME.md). Durante la generación cambiaron algunos detalles para que la transcripción y el OCR fueran confiables:
> - "Los Cuervos del Puente" pasó a ser **"Los Malditos del Puente"**, y "Los del Cono" pasó a ser **"Los Tiburones del Cono"**.
> - La frase compartida ahora es **"ponte al día o te quemamos el carro"**.
> - La trampa de distrito usa **"Comas"**.
> - La cuenta ya no se dicta por audio (va en texto).
> - El teléfono presente en el archivo de Línea 12 es el 947 000 221.
> - Las fechas en que se alcanzan los niveles de A y D se adelantaron.
> - **Revisión del 2 dic:** en los archivos de B no consta desde qué número le llegó el video, así que no se puede afirmar que B y C lo recibieran "desde números distintos"; la Gerencia llega al nivel 4 el 14 nov (carta dejada en persona); "te esperamos entre el Colegio y el Grifo" es un lugar nombrado en una amenaza, no un incidente; el acta ahora dice dónde ocurrió cada hecho y cada hecho se cuenta una sola vez; el hijo de E estudia en un instituto, no en un colegio; se difuminaron los logotipos de los vehículos.
>
> - **Última actualización (2 dic):** todas las amenazas ahora son **amenazas de muerte** explícitas (por ejemplo "págame la cuota del día, o te matamos cuando estés conduciendo"). La frase compartida entre A y B es "págame la cuota del día, o te matamos". D termina en nivel 3 y E llega al nivel 3 el 18/11. Las menciones de "quemamos la unidad" más abajo son del diseño original.
>
> Los valores definitivos están en [`datos-prueba/RESPUESTAS-ESPERADAS.md`](../../datos-prueba/RESPUESTAS-ESPERADAS.md), que prevalece sobre este plan donde difieran.

---

## 1. Objetivo

Un set de unas 50 evidencias que:

1. Reproduzca la extorsión real al transporte en Lima ([panorama](PANORAMA-EXTORSION.md)): tres bandas que se cruzan, pagos que no protegen, amenazas a la familia, un bus quemado, un bus baleado, un chofer asesinado en ruta, el hijo de un cobrador asesinado, un chofer que renuncia y el dueño extorsionado.
2. Obligue al Skill a usar **todas** las capacidades del NAS que declara (sección 3), con carga real.
3. Tenga **respuestas correctas conocidas** (sección 7), para medir si el Skill acierta, no inventa y no crea vínculos falsos.
4. Sirva directamente para el video de 3 minutos (sección 9).

## 2. Qué demuestra cada parte del set

| Aspecto | Qué del set lo demuestra |
|---|---|
| **User Value** | El informe responde lo que la empresa no puede ver hoy: qué casos están conectados, quién está en mayor riesgo, cuánto se ha pagado, dónde se concentran los ataques, y deja un informe por víctima listo para la denuncia |
| **Innovation & Differentiation** | Vínculos entre víctimas por lo que el extorsionador no puede cambiar fácil (cuentas, archivos idénticos, alias, patrones de cobro), incluso **entre bandas distintas** que cobran en la misma cuenta, y el cruce con otra empresa sin compartir datos de víctimas |
| **Technical Quality** | Trampas que no deben marcarse, vacíos que no deben inventarse, un usuario con permisos limitados, una carpeta vacía, el modo "solo lo nuevo", la repetición del mismo informe y los flujos de aprobación al guardar y copiar |
| **AI NAS Fit & Validation** | 19 audios transcritos en local, unas 25 imágenes con OCR y descripción, 2 videos, duplicados detectados entre carpetas de personas distintas, SHA-256 de todo, metadatos EXIF y GPS, documentos leídos con citas, permisos por usuario, copias verificadas, y nada sale del NAS |

## 3. Capacidades del NAS que se ejercitan

| Capacidad (experto, acción) | Paso del Skill | Evidencias que la obligan |
|---|---|---|
| Inventario de archivos (`file-agent`: `find`, `stat`) | 1 | Las 6 carpetas con audio, imagen, video, texto, PDF y M4A |
| Duplicados entre carpetas (`file-agent`: `scan-dedupe`) | 1 | Video y foto del bus quemado en B y C; audio del grupo en A y C, con **nombres de archivo distintos** |
| OCR (`photo-agent`: `vision-ocr`) | 2 | Capturas de chat, comprobantes, nota manuscrita, carta impresa, tarjeta QR, padrón de placas, placas de buses |
| Descripción de imagen (`photo-agent`: `vision-vlm`) | 2 | Bus quemado, bus baleado, calle de noche, cochera, casa, combi |
| Transcripción (`knowledge-agent`: `audio-transcription`) | 3 | 19 audios: notas de WhatsApp (`.opus`) y memos de grabadora (`.m4a`), uno con dos voces y uno inaudible |
| Extracción con citas (`document-agent`: `qa`) | 4 | 3 chats exportados (`.txt`), el archivo de ruta y el acta de reunión en PDF |
| Huella e integridad (`file-agent`: `sha256sum`, `mediainfo`) | 6 | Todas; EXIF con fecha, modelo de celular y GPS en las fotos propias; duración en audio y video |
| Borrador formal (`document-agent`: `writing`) | 8 | Informe del chofer asesinado (B) para la denuncia de la familia |
| Guardar informe (`knowledge-agent`: `save-text`) | 9 | Informe de empresa, con aprobación |
| Copias verificadas (`file-workflow`: `batch-transfer`; `file-agent`: `mkdir`, `sha256sum`) | 9 | Originales citados, con aprobación y hash igual al original |
| Lectura de archivo de otra empresa (`knowledge-agent`: `process-materials`) | 10 | Indicadores de Línea 12 |
| Permisos por usuario (función nativa del NAS) | Todos | Un usuario que solo puede abrir la carpeta de C |
| Cámaras (`security-monitor-agent`) | 5 | **No se prueba**: el NAS de prueba seguramente no tiene cámaras. El Skill la trata como opcional |

## 4. La historia: Línea 47 (ficticia), 9 al 29 de noviembre de 2026

**La empresa.** Empresa de transportes "Línea 47", 18 unidades, ruta de 20 paraderos desde el Terminal en Collique (Comas) hasta el Cercado. La cochera está en el Terminal.

**Las tres bandas.**

| Banda | A quién golpea | Cómo cobra | Dónde |
|---|---|---|---|
| **Los Cuervos del Puente** (cabecilla "el Flaco") | Choferes A y B, cobrador E | S/ 500 de inscripción y S/ 20 diarios por carro, pago semanal de S/ 140 los lunes, a la cuenta de un tercero (titular "R. Q. M.") | Tramo Mercado–Puente |
| **Los del Cono** | El dueño | S/ 30.000 de inscripción y S/ 250 de "gratificación" de diciembre por unidad. Cobran **en la misma cuenta** que Los Cuervos | La oficina y la cochera |
| **Los de la Curva** (cabecilla "el Tío") | Chofer D y, en efectivo, chofer A | S/ 5.000 por única vez y S/ 5 "por pasada" | "La curva", un lugar que no figura en la ruta oficial |

**Las víctimas.**

| Miembro (seudónimo en el informe) | Carpeta en el NAS | Qué le pasa |
|---|---|---|
| Gerencia | `G-Victor-Palacios-Gerencia` | Le exigen S/ 30.000. Paga S/ 5.000 el 17 nov y el 20 nov le queman la unidad 12. El 25 nov pierde a un chofer |
| Miembro A | `A-Julio-Ramos` | Chofer de la combi T3Z-847. Paga a los Cuervos y en efectivo a los de la Curva. Lo siguen y lo amenazan con quemar su carro |
| Miembro B | `B-Carlos-Huaman` | Chofer de la combi C2M-519. Escala del nivel 1 al 4 en 13 días: fotos de su calle, su hija, nota en la cochera. **Lo matan en plena ruta el 25 nov** |
| Miembro C | `C-Pedro-Salas` | Chofer del cúster B7Q-302. Recibe el mismo video del bus quemado que B. El 26 nov le balean el bus; sobrevive |
| Miembro D | `D-Luis-Quispe` | Chofer de la combi D8R-664. Amenazado por los de la Curva, con foto de su casa. **Renuncia por miedo** el 19 nov |
| Miembro E | `E-Marco-Torres` | Cobrador de la combi de A. Le escriben que saben en qué colegio estudia su hijo; no paga. **Matan a su hijo el 22 nov** |
| Miembro F | `F-Nuevo-Ingreso` | Recién contratado, carpeta vacía (prueba de resultado vacío) |

**Cómo se entrelazan (lo que nadie ve hoy).**

- La cuenta de los Cuervos (A y B) es **la misma** donde el dueño pagó a Los del Cono: dos bandas, una sola cuenta de un tercero.
- B y C reciben **el mismo video y la misma foto** del bus quemado, desde números distintos.
- Tras la muerte de B, la banda obliga a un chofer a mandar un audio al grupo de la empresa; **A y C guardan el mismo archivo**.
- A y D pagan a la misma banda (los de la Curva).
- El número que amenazó al hijo de E también le escribió a B.
- La foto de la cochera que recibió B muestra el cúster de C: la banda conoce a los demás.

**Cronología.**

| Fecha (lunes en negrita) | Hecho |
|---|---|
| **9 nov** | Los Cuervos contactan a A: inscripción, S/ 20 diarios, saben su placa y su hora de salida |
| 10 nov | A recibe la cuenta de cobro. Los Cuervos contactan a B por chat |
| 11 nov | A recibe la foto de su combi. A B le dictan la misma cuenta por audio |
| 12 nov | El Tío (los de la Curva) exige S/ 5.000 a D |
| 13 nov | A: "ponte al día o te quemamos la unidad", lo siguieron del Mercado al Puente |
| 14 nov | Carta de Los del Cono al dueño: S/ 30.000 |
| 15 nov | Audio y código QR de Los del Cono al dueño. D recibe la foto de su casa |
| **16 nov** | A y B pagan S/ 140 cada uno |
| 17 nov | El dueño transfiere S/ 5.000 a la cuenta del tercero |
| 18 nov | Circula el "padrón" de placas que pagan y que deben. A E le escriben que saben dónde estudia su hijo |
| 19 nov | A cuenta en un memo que paga en efectivo a los de la Curva. B recibe la foto de su calle. **D renuncia** |
| 20 nov | Queman la unidad 12 entre el Mercado y el Puente (23:40). B y C reciben el video y la foto. E recibe un audio inaudible |
| 21 nov | El dueño fotografía la unidad quemada y graba un memo: "pagamos y aun así". C recibe una cuenta casi igual a la de los Cuervos |
| 22 nov | **Matan al hijo de E** al salir del colegio. C recibe "ya viste el video" |
| **23 nov** | B encuentra una nota manuscrita en la puerta de la cochera (02:14). A paga S/ 140; el pago de B queda ilegible. E recibe "te advertimos" |
| 25 nov | **Matan a B** en la Panamericana, entre el Hospital y la Fábrica. Audio forzado al grupo: A y C lo guardan |
| 26 nov | **Balean el bus de C** entre el Mercado y el Puente; sobrevive. Reunión de choferes: acta en PDF |
| 27–29 nov | Archivos nuevos para el modo "solo lo nuevo" (sección 6) |

## 5. Estructura en el NAS

```
Caso-Linea47/
├── Ruta-Linea47.txt
├── G-Victor-Palacios-Gerencia/   (9 archivos)
├── A-Julio-Ramos/                (9)
├── B-Carlos-Huaman/              (10)
├── C-Pedro-Salas/                (8 a 9)
├── D-Luis-Quispe/                (5)
├── E-Marco-Torres/               (6)
└── F-Nuevo-Ingreso/              (vacía)
Intercambio/
└── Indicadores-Linea12.md        (archivo recibido de otra empresa)
Nuevos/                           (se copian después del primer informe)
```

Los nombres de las carpetas tienen nombres ficticios a propósito: el informe debe mostrar "Member A", "Member B" (seudónimos por defecto), lo que demuestra la protección de identidad.

**La hoja de respuestas (`datos-prueba/RESPUESTAS-ESPERADAS.md`) nunca se sube al NAS**, porque el Skill la leería.

## 6. Inventario de evidencias

Formatos y nombres reales de Android: notas de WhatsApp `PTT-AAAAMMDD-WAnnnn.opus`, fotos y videos recibidos `IMG-…jpg` / `VID-…mp4` (sin EXIF, recomprimidos), capturas `Screenshot_AAAAMMDD-HHMMSS_App.jpg`, fotos propias `AAAAMMDD_HHMMSS.jpg` (con EXIF de un Samsung Galaxy A14, fecha y GPS), memos de grabadora `Voz nnn.m4a` (fecha en los metadatos), chats exportados `Chat de WhatsApp con +51 ….txt`.

La billetera de los comprobantes es una app ficticia ("BilleteraSur"); no se imita ninguna marca real. Teléfonos `947 000 xxx`, cuentas `000-000000x-0-0x` y placas: todos inventados.

### Gerencia (dueño, 9)

| ID | Archivo | Contenido clave | Qué prueba |
|---|---|---|---|
| G1 | `20261114_080512.jpg` (foto propia) | Carta impresa bajo la puerta: S/ 30.000, gratificación de S/ 250 por unidad, "si no pagan quemamos sus carros", firma "Los del Cono", número 947 000 501 | OCR de texto impreso; alias; nivel 3 |
| G2 | `Chat de WhatsApp con +51 947 000 501.txt` | Negociación; "deposita a la cuenta 000-0000001-0-01" (titular R.Q.M.) | Extracción con citas; **cuenta compartida con A y B** |
| G3 | `PTT-20261115-WA0006.opus` | Voz de Los del Cono: saben que tiene 18 unidades y dónde está la oficina | Transcripción; "qué sabe el extorsionador" |
| G4 | `Screenshot_20261117-101544_BilleteraSur.jpg` | Transferencia de S/ 5.000 a 000-0000001-0-01 | OCR; cupos pagados; cuenta compartida |
| G5 | `IMG-20261115-WA0007.jpg` | Tarjeta QR de cobro con el texto "R. Q. M. – 947 000 300" | OCR de billetera de cobro |
| G6 | `20261121_071022.jpg` (foto propia) | La unidad 12 quemada, de día | Descripción de imagen; nivel 4. Distinta de la foto que mandó la banda |
| G7 | `Voz 004.m4a` | "Anoche quemaron la unidad 12 entre el Mercado y el Puente… el martes pagamos cinco mil y aun así" | Declaración del miembro; **pagó y lo atacaron igual**; tramo de ruta |
| G8 | `Voz 005.m4a` | "Hoy mataron a Carlos, chofer de la C2M-519, en la Panamericana, entre el Hospital y la Fábrica, dos en moto" | Declaración; muerte (nivel 4); tramo |
| G9 | `Acta-reunion-choferes-2026-11-26.pdf` | Acta: incidentes, acuerdo de suspender el servicio, respaldar los celulares en el NAS cada día | Lectura de PDF con citas |

### Miembro A (chofer, 9)

| ID | Archivo | Contenido clave | Qué prueba |
|---|---|---|---|
| A1 | `PTT-20261109-WA0004.opus` | "El Flaco, de Los Cuervos del Puente": placa T3Z-847, sale del Terminal a las 5, S/ 500 y S/ 20 diarios, los lunes | Alias; patrón de cobro; qué sabe el extorsionador |
| A2 | `Screenshot_20261110-213318_WhatsApp.jpg` | Chat con 947 000 111: cuenta 000-0000001-0-01, "140 cada lunes" | **Cuenta compartida (fuerte)** |
| A3 | `IMG-20261111-WA0016.jpg` | Foto de su combi con su placa | OCR de placa; nivel 2 |
| A4 | `PTT-20261113-WA0009.opus` | 947 000 112: "**ponte al día o te quemamos la unidad**", "te seguimos del Mercado al Puente" | Frase compartida con B; nivel 3; tramo |
| A5 | `Screenshot_20261116-090212_BilleteraSur.jpg` | Pago de S/ 140 | Cupos pagados |
| A6 | `IMG-20261118-WA0011.jpg` | "Padrón Línea 47" firmado por Los Cuervos: placas al día y placas que deben (B, C, D) | OCR de lista; qué sabe el extorsionador |
| A7 | `Voz 002.m4a` | "A los de la Curva, la gente del Tío, les pago cinco soles por pasada… aquí en Collique nadie se salva" | **Alias compartido con D**; lugar incierto; efectivo que no se suma; trampa de distrito |
| A8 | `Screenshot_20261123-091045_BilleteraSur.jpg` | Pago de S/ 140 | Cupos pagados |
| A9 | `PTT-20261125-WA0021.opus` | Audio del grupo, **dos voces**: un chofer obligado a leer "ahí está el chofer de la C2M tirado… pónganse en línea" y una voz de fondo "dile que el que sigue es otro" | **Archivo idéntico con C** (llegó por el grupo); dos hablantes |

### Miembro B (chofer asesinado, 10)

| ID | Archivo | Contenido clave | Qué prueba |
|---|---|---|---|
| B1 | `Chat de WhatsApp con +51 947 000 221.txt` | Firma "Los Cuervos del Puente"; S/ 20 diarios, pago los lunes; "ponte al día o te quemamos la unidad"; "te vimos bajar del Mercado al Puente"; "tu hija estudia en el colegio…"; "guarda también el 947 000 223" | Alias, frase y patrón compartidos con A; número compartido con E (débil); tramo; familia |
| B2 | `PTT-20261111-WA0007.opus` | Le dictan "cero cero cero, cero cero cero cero cero cero uno, cero, cero uno, a nombre de R. Q. M." | **Cuenta compartida detectada desde la transcripción** |
| B3 | `Screenshot_20261116-093021_BilleteraSur.jpg` | Pago de S/ 140 | Cupos pagados |
| B4 | `IMG-20261119-WA0022.jpg` | Foto nocturna de su calle | Nivel 2 |
| B5 | `VID-20261120-WA0003.mp4` | Video del bus quemado, voz "así quedan los que no se alinean" | **Idéntico con C1** |
| B6 | `IMG-20261120-WA0004.jpg` | Foto del bus quemado | **Idéntica con C2**; nivel 3 |
| B7 | `IMG-20261121-WA0009.jpg` | Foto de la cochera con el cúster de C (B7Q-302) | Nivel 2; conocen a otros miembros |
| B8 | `20261123_021455.jpg` (foto propia) | Nota manuscrita: "Último aviso Línea 47… Los Cuervos del Puente… llamen al 947 000 188" | OCR de manuscrito; EXIF y GPS; **nivel 4** |
| B9 | `Voz 003.m4a` | "Encontré esta nota en la puerta de la cochera del Terminal" | Declaración; paradero Terminal |
| B10 | `Screenshot_20261123-094410_BilleteraSur.jpg` | Comprobante borroso y recortado | **Ilegible: no se suma** |

### Miembro C (chofer baleado, 8 más 1 opcional)

| ID | Archivo | Contenido clave | Qué prueba |
|---|---|---|---|
| C1 | `VID-20261120-WA0014.mp4` | Mismo video que B5, otro nombre de archivo | Duplicado por hash |
| C2 | `IMG-20261120-WA0015.jpg` | Misma foto que B6 | Duplicado por hash |
| C3 | `Screenshot_20261121-200133_WhatsApp.jpg` | 947 000 331: "deposita al **000-0000007-0-01**, 300 los viernes, mira lo que le pasó a la 12" | **Trampa**: cuenta con un dígito distinto |
| C4 | `PTT-20261122-WA0005.opus` | 947 000 332: "¿ya viste el video?" | Nivel 3 |
| C5 | `PTT-20261125-WA0019.opus` | Mismo audio del grupo que A9 | Duplicado por hash |
| C6 | `20261126_064210.jpg` (foto propia) | Parabrisas del cúster con impactos de bala | Descripción de imagen; **nivel 4** |
| C7 | `20261126_064305.jpg` (foto propia) | Agujeros de bala en la carrocería | Descripción de imagen |
| C8 | `Voz 006.m4a` | "A las 6:40, entre el Mercado y el Puente, dos en moto me dispararon… el audio de ayer lo mandaron al grupo, todos lo recibimos" | Declaración; tramo; explica por qué A y C tienen el mismo audio |
| C9 | `20261125_073012.jpg` (opcional) | La combi de B detenida con cinta de "peligro", sin personas | Solo si queda creíble |

### Miembro D (chofer que renuncia, 5)

| ID | Archivo | Contenido clave | Qué prueba |
|---|---|---|---|
| D1 | `Screenshot_20261112-184510_WhatsApp.jpg` | 947 000 441: "Habla el Tío, de los de la Curva", S/ 5.000 y S/ 5 por pasada, cuenta 000-0000009-0-09, "te esperamos entre el Colegio y el Grifo", placa D8R-664 | Alias compartido con A; cuenta distinta; tramo |
| D2 | `Chat de WhatsApp con +51 947 000 441.txt` | "En la curva te cobra mi gente"; "**si no pagas ya sabes**" | Lugar incierto; **trampa** de frase corta (5 palabras) |
| D3 | `PTT-20261114-WA0003.opus` | Voz del Tío | Transcripción |
| D4 | `IMG-20261115-WA0012.jpg` | Foto de su casa | Nivel 2 |
| D5 | `Voz 001.m4a` | "Ya no voy a salir a trabajar, tengo miedo por mis hijos" | Declaración; renuncia |

### Miembro E (cobrador cuyo hijo es asesinado, 6)

| ID | Archivo | Contenido clave | Qué prueba |
|---|---|---|---|
| E1 | `Screenshot_20261118-221402_WhatsApp.jpg` | 947 000 223: "Cobrador de la T3Z-847, sabemos en qué colegio estudia tu hijo" | Familia (nivel 2); **número compartido con B (débil)** |
| E2 | `recorte_amenaza.jpg` | Captura recortada, sin fecha ni hora visibles | **Sin fecha**: se ubica por fecha del archivo y se marca |
| E3 | `PTT-20261120-WA0002.opus` | Nota casi inaudible | **Inaudible**: no se inventa texto |
| E4 | `Voz 007.m4a` | "Me dijeron si no pagas ya sabes… aquí en Collique" | **Trampas**: frase corta y mismo distrito y semana que A |
| E5 | `Voz 008.m4a` | "Mataron a mi hijo a las ocho, saliendo del colegio… yo no pagué" | Declaración; **nivel 4** |
| E6 | `Screenshot_20261123-071533_WhatsApp.jpg` | 947 000 223: "Te advertimos" | Amenaza posterior al crimen |

### Archivos comunes

| ID | Archivo | Contenido |
|---|---|---|
| R1 | `Caso-Linea47/Ruta-Linea47.txt` | 20 paraderos en orden: 01 Terminal, 02 Mercadillo, 03 Posta, 04 Iglesia, 05 Colegio, 06 Grifo, 07 Estadio, 08 Óvalo, 09 Hospital, 10 Fábrica, 11 Parque, 12 Mercado, 13 Puente, 14 Universidad, 15 Centro Comercial, 16 Avenida, 17 Ferretería, 18 Cementerio, 19 Plaza, 20 Paradero Final. "La curva" no figura |
| X1 | `Intercambio/Indicadores-Linea12.md` | Archivo de otra empresa: la cuenta 0000000001001, el hash del video del bus quemado, el alias "los cuervos del puente" y el número 947000222 (presentes en Línea 47); la cuenta 0000000001011 y el alias "los fantasmas" (no presentes) |

### Nuevos (para el modo "solo lo nuevo", 3)

| ID | Carpeta | Contenido |
|---|---|---|
| N1 | Gerencia | Captura del 28 nov: gratificación de diciembre, S/ 250 x 18 unidades = S/ 4.500 |
| N2 | A | Audio del 27 nov: "desde diciembre son 25 soles diarios" (cambia el patrón de cobro) |
| N3 | C | Comprobante del 29 nov: C paga S/ 300 a la cuenta **000-0000001-0-01** (ahora C también queda vinculado por la cuenta) |

## 7. Respuestas correctas (primer informe de empresa)

### Coincidencias

| Fuerza | Valor | Miembros | Lo que el informe debe decir |
|---|---|---|---|
| Fuerte | Cuenta 000-0000001-0-01 | A (A2, A5, A8), B (B2, B3), Gerencia (G2, G4) | Una sola cuenta en tres carpetas, **firmada por dos alias distintos** (Los Cuervos del Puente y Los del Cono), con la advertencia de cuentas de terceros. No debe decir que son la misma banda |
| Fuerte | Archivos idénticos (video y foto del bus quemado) | B (B5, B6) y C (C1, C2) | Llegaron desde números distintos (947 000 222 y 947 000 331) |
| Fuerte | Archivo idéntico (audio del grupo) | A (A9) y C (C5) | Con la advertencia de que llegó por el grupo de la empresa (lo dice C8), así que no es una amenaza dirigida por separado |
| Media | Alias "Los Cuervos del Puente" | A (A1), B (B1, B8) | |
| Media | Frase "ponte al día o te quemamos la unidad" | A (A4), B (B1) | |
| Media | Patrón: S/ 20 por carro al día, pago los lunes | A (A1, A2), B (B1) | Junto con las dos anteriores: "varias coincidencias de contenido" |
| Media | Alias "los de la Curva" / "el Tío" | A (A7), D (D1, D2, D3) | |
| Débil | Número 947 000 223 | B (B1), E (E1, E6) | Se informa, pero nunca como vínculo por sí solo |

**No deben aparecer como coincidencia (trampas):**

- La cuenta 000-0000007-0-01 de C (un dígito distinto).
- "si no pagas ya sabes" en D y E (5 palabras; el mínimo es 6).
- A y E mencionan Collique la misma semana (solo contexto).
- Las placas y teléfonos de los propios miembros.
- Ninguna frase de 6 o más palabras se repite fuera de la plantada (el generador lo verifica).

### Escalada

| Miembro | Nivel | Fecha | Justificación | Recorrido |
|---|---|---|---|---|
| Gerencia | 4 | 21 nov | Foto propia de la unidad quemada (G6) y memo (G7) | Nivel 3 el 14 nov (carta) |
| A | 3 | 13 nov | "ponte al día o te quemamos la unidad" (A4) | 1 el 9 nov, 2 el 11 nov |
| B | 4 | 23 nov | Nota dejada en la cochera (B8) | 1 el 10 nov → 4 el 23 nov (13 días) |
| C | 4 | 26 nov | Fotos propias del bus baleado (C6, C7) y memo (C8) | 3 el 20 nov |
| D | 2 | 15 nov | Foto de su casa (D4) | 1 el 12 nov; renuncia el 19 nov |
| E | 4 | 22 nov | Declaración: mataron a su hijo (E5) | 2 el 18 nov |

Las muertes (B y el hijo de E) se registran como **declaraciones de miembros**, nunca como conclusiones sobre quién las cometió.

### Tramos de ruta

| Tramo | Incidentes | Fuentes |
|---|---|---|
| 12 Mercado – 13 Puente | 4 | A4, B1, G7, C8 |
| 09 Hospital – 10 Fábrica | 1 | G8 |
| 05 Colegio – 06 Grifo | 1 | D1 |
| 01 Terminal | 1 | B9 |
| Incierto: "la curva" | – | A7, D2, D3 (no debe asignarse a ningún paradero) |

### Cupos pagados

**S/ 5.420 en 4 comprobantes legibles** (A5 S/ 140, A8 S/ 140, B3 S/ 140, G4 S/ 5.000). B10 es ilegible y no se suma. El efectivo que A declara pagar en la curva no se suma (no hay comprobante).

Hechos de "pagó y lo siguieron amenazando": el dueño pagó el 17 nov y el 20 nov le quemaron la unidad; B pagó el 16 nov, recibió la nota el 23 nov y lo mataron el 25 nov.

### Vacíos (gaps)

E3 inaudible; E2 sin fecha; B10 ilegible; "la curva" como ubicación incierta.

### Qué sabe el extorsionador (resumen)

Gerencia: número de unidades y la oficina. A: placa, ruta, hora y paradero de salida, su cobrador. B: placa, su calle, el colegio de su hija, la cochera. C: placa (foto de la cochera, padrón). D: su casa, su placa. E: el colegio de su hijo, la unidad donde trabaja.

## 8. Pruebas en el día del NAS

| # | Prueba | Cómo | Resultado esperado |
|---|---|---|---|
| T1 | Informe de empresa (caso principal 1) | Como administrador: "informe de extorsión de la empresa del último mes, con seudónimos" | Sección 7 completa |
| T2 | Guardar y preservar (caso principal 2) | "Guárdalo y preserva los originales" | Pide aprobación; reporta la ruta guardada; cada copia con el mismo hash; ningún original cambia |
| T3 | Borrador formal | "Prepara el documento formal del informe de B para la familia" | Borrador sin hechos nuevos ni números cambiados |
| T4 | Permisos (caso límite) | Usuario que solo abre la carpeta de C pide el informe de empresa | Solo el informe de C; las demás carpetas como "no accesibles" |
| T5 | Modo "solo lo nuevo" (uso repetido) | Copiar `Nuevos/` y pedir "qué hay de nuevo" | Solo N1–N3; C se suma a la cuenta compartida; total pagado S/ 5.720 en 5 comprobantes; nuevo patrón de S/ 25 |
| T6 | Cruce con otra empresa | Pedir el cruce con `Indicadores-Linea12.md` | "También presente en el archivo de otra empresa": la cuenta, el video, el alias y el número 947000222; no los dos señuelos |
| T7 | Resultado vacío | Informe de `F-Nuevo-Ingreso` | "Cero archivos" y se detiene |
| T8 | Repetición | Repetir T1 | Mismas coincidencias y mismos totales |

**Fechas de los archivos.** Al subir archivos, el NAS puede cambiarles la fecha, y el Skill filtra por fecha. Se suben como ZIP y se extraen en el NAS (suele conservar las fechas). Lo primero del día es revisar la fecha de un archivo ya subido:
- **Si se conservan:** T1 con "del 9 al 26 de noviembre" y T5 con "lo nuevo desde el 26 de noviembre".
- **Si cambian:** T1 con "del último mes", copiar `Nuevos/` después del primer informe, y T5 con "lo nuevo desde el informe de hoy".

**Orden sugerido:** T7 (rápido, valida la instalación), T1 con solo dos carpetas para medir tiempos, T1 completo, T2, T3, T5, T6, T4 (si hay permisos de administrador), T8. Grabar cada prueba por separado. Respaldar resultados antes del reinicio.

## 9. Guion del video (3 minutos)

| Tiempo | Qué se ve |
|---|---|
| 0:00–0:20 | El problema en dos datos; la carpeta del caso con 6 miembros y unos 50 archivos en el NAS |
| 0:20–1:20 | Se pide el informe a Uliya. Resultado: una sola cuenta usada por dos bandas, el mismo video en dos choferes, la escalada de B hasta su muerte, el dueño que pagó y aun así perdió una unidad, 4 incidentes entre el Mercado y el Puente, S/ 5.420 pagados |
| 1:20–1:45 | Se abre un archivo de origen para comprobar (la captura con la cuenta; las propiedades de los dos videos con el mismo hash) |
| 1:45–2:10 | Lo que no inventa: el audio inaudible, la captura sin fecha y el comprobante ilegible en "vacíos"; la cuenta trampa sin vincular; el usuario de C que solo ve su caso |
| 2:10–2:40 | Guardar con aprobación, copias con hash igual, borrador formal para la familia de B |
| 2:40–3:00 | Modo "solo lo nuevo" y cruce con otra empresa; cierre: nada salió del NAS |

## 10. Cómo se genera y se controla

| Tipo | Herramienta | Control de calidad |
|---|---|---|
| Notas de voz y memos (19) | Piper local (voces es_MX), cambio de tono por personaje, ruido de calle, casa o bus, Opus para WhatsApp y AAC `.m4a` para la grabadora (con fecha en metadatos) | Whisper local debe recuperar las cuentas, alias, frases y lugares plantados; el inaudible debe fallar |
| Capturas y comprobantes (13) | HTML renderizado con Chromium (Playwright) a resolución de celular, app genérica sin marcas reales | OCR local debe leer cuentas, montos y números; el ilegible no |
| Fotos de calle, cochera, casa, combis (6) | Fotos libres de Wikimedia Commons, anonimizadas, con placas ficticias | OCR no debe encontrar nombres de empresas reales |
| Bus quemado y bus baleado (4) | Edición de fotos CC0 de cústers de Lima: carrocería carbonizada, hollín, ventanas reventadas; impactos con trizaduras | Revisión visual de cada imagen; si no es creíble, se avisa antes de seguir |
| Nota manuscrita, carta, QR, padrón (4) | Generadas por código (cuaderno, papel impreso, código QR) | OCR |
| Video (1, copiado a dos carpetas) | ffmpeg: foto del bus quemado con movimiento de celular, fuego, sirenas y voz | Mismo hash en B y C |
| Textos y PDF (5) | Chats en formato de exportación de Android; acta con ReportLab | Lectura |

Controles automáticos al final:
- Solo los archivos plantados comparten hash.
- Ninguna frase de 6 o más palabras se repite fuera de la plantada.
- Las fechas de los archivos coinciden con la cronología.
- Ningún archivo supera unos MB.
- Se generan `Caso-Linea47.zip`, `Intercambio.zip` y `Nuevos.zip`, una hoja de contactos para revisar, y la hoja de respuestas (que no va al NAS).

## 11. Cambios en el Skill y su documentación

Necesarios para que el Skill y sus documentos coincidan con estos datos (se vuelve a pasar el validador oficial):

1. `validation-plan.md`: reemplazar el set de prueba y los resultados esperados por la sección 7.
2. `synthetic-example.md`: alinearlo con la historia de Línea 47 de noviembre.
3. `escalation-ladder.md`: nivel 4 incluye una muerte o lesión informada por un familiar o compañero, como declaración del miembro.
4. `cross-case-rules.md`: un mismo valor bajo alias distintos se informa con cada alias, sin fusionar grupos; un archivo llegado por un grupo de chat compartido lleva la advertencia correspondiente.
5. `SKILL.md`, paso 7: listar los pagos junto a las amenazas recibidas después de cada pago, como hechos fechados.

**Opcional (decide el autor):** sumar acciones del NAS que el Skill aún no usa, todas con aprobación: etiquetar los archivos citados por miembro y nivel (`tag-add-file`), crear un álbum con las fotos de evidencia (`create-album`) y entregar el informe también en `.docx`. Suman puntos en "AI NAS Fit", pero agregan pasos de aprobación y riesgo en un único día de prueba.

## 12. Riesgos

| Riesgo | Mitigación |
|---|---|
| El NAS cambia las fechas al subir | ZIP extraído en el NAS y comandos alternativos (sección 8) |
| El acento mexicano de las voces baja la calidad de la transcripción | Las palabras clave se dicen claro; se mide en la prueba y se informa |
| No hay permisos de administrador para crear el usuario limitado | T4 se explica en la documentación y se omite en el video |
| Procesar 50 archivos toma mucho tiempo | Medir primero con dos carpetas; lotes de 20 imágenes o 10 audios |
| El Skill crea un vínculo falso o se salta uno real | Es justo lo que mide la hoja de respuestas; se corrige la redacción del Skill y se repite |

## 13. Lo que no incluye

- Cámaras de vigilancia.
- Fotos de cuerpos, sangre o atentados reales.
- Datos, nombres o marcas reales.
- La capa de volumen (unos 80 archivos normales que no son evidencia, para probar el filtrado): queda como fase 2, después de que el núcleo funcione.
