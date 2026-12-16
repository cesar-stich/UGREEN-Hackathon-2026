# Guía del día de prueba en el NAS

Tu ventana: **del 2 de diciembre a las 20:00 PT (23:00 en Lima) al 3 de diciembre a las 19:00 PT (22:00 en Lima).** Las credenciales temporales llegan por correo cuando empieza la ventana. Mantén abierta tu sesión de UGREEN Cloud.

Lo que no esté confirmado en el NAS real va marcado **(verificar)**: los menús exactos de UGOS y de Uliya pueden variar.

---

## 1. Antes de que empiece (hoy)

Descarga del repo `Extortion-Case-Hub-` (rama `ccr-687be5f0-07rvyl`, o `main` cuando la fusiones):

| Archivo | Para qué |
|---|---|
| `extortion-case-hub-v2-rc3.zip` (raíz del repo) | El Skill que vas a publicar e instalar (`rc1` y `rc2` quedan solo como respaldo) |
| `datos-prueba/paquetes/Caso-Linea47.zip` | El caso (6 carpetas de miembros, la carpeta vacía y la ruta) |
| `datos-prueba/paquetes/Intercambio.zip` | El archivo de indicadores de "Línea 12" |
| `datos-prueba/paquetes/Nuevos.zip` | Los 3 archivos del modo "solo lo nuevo" (se suben después) |
| `datos-prueba/paquetes/*-planB-m4a.zip` | Plan B: el mismo caso con las notas de voz en `.m4a`, solo si T0 muestra que el NAS no acepta `.opus` |
| `datos-prueba/RESPUESTAS-ESPERADAS.md` | Tu hoja de corrección. **No se sube al NAS** |
| `datos-prueba/hoja-de-contactos.jpg` | Vista rápida de las 53 evidencias |

Prepara también:
- Un grabador de pantalla (OBS Studio, o Win+Alt+R en Windows) a 1080p.
- Un bloc de notas para anotar la hora de inicio y fin de cada prueba.
- Esta guía abierta en otra pantalla.

## 2. Preparar el NAS (unos 30 minutos)

1. **Entra al NAS** con las credenciales del correo, desde el navegador.
2. **Publica e instala el Skill.**
   - El kit indica que los Skills se suben a SkillHub (`skills.ugreen.com/skill-hub/publish`), y tu cuenta está habilitada para el entorno de prueba.
   - Sube `extortion-case-hub-v2-rc3.zip` y luego instálalo desde Uliya o desde Skill Hub en el NAS, siguiendo las instrucciones del correo **(verificar)**.
3. **Crea la carpeta compartida** `Extorsion` en el administrador de archivos y, dentro, la carpeta `Informes` para los resultados.
4. **Sube y extrae** `Caso-Linea47.zip` e `Intercambio.zip` dentro de `Extorsion` ("Extraer aquí").
   - Deben quedar `Extorsion/Caso-Linea47/...` y `Extorsion/Intercambio/Indicadores-Linea12.md`.
   - **No subas todavía** `Nuevos.zip`.
5. **Revisa las fechas.** Abre las propiedades de `Caso-Linea47/A-Julio-Ramos/PTT-20261109-WA0004.opus`:
   - Si dice **9 de noviembre de 2026** (20:47 hora de Lima, o la misma hora en otra zona), las fechas se conservaron.
   - Si dice **hoy**, el NAS las cambió. **No pasa nada:** los pedidos de abajo usan "del 1 de noviembre de 2026 a hoy", que funciona en ambos casos.
6. **Para el álbum:** en la app Fotos ve a Configuración, Alcance de carpetas, y agrega `Extorsion/Caso-Linea47` **(verificar)**. Espera unos minutos a que indexe.
7. **Usuario limitado (solo si tu cuenta es administradora):**
   - Crea el usuario `chofer_c`.
   - En las propiedades de la carpeta compartida, en Permisos, dale lectura solo a `Extorsion/Caso-Linea47/C-Pedro-Salas`.
   - Si no tienes permisos de administrador, salta la prueba T4 y anótalo.

## 3. Pruebas en orden

Usa los pedidos tal cual. Están en español porque los datos son de Perú. Si quieres que el informe salga en inglés para el video, agrega al final: **"Respóndeme en inglés."** Graba cada prueba por separado.

### T0. Formatos del NAS (5 minutos, antes de usar el Skill)
Pídele a Uliya directamente, sin mencionar el Skill:
> Transcribe el audio Extorsion/Caso-Linea47/A-Julio-Ramos/PTT-20261113-WA0009.opus. El idioma del audio es español.

> Transcribe el audio Extorsion/Caso-Linea47/D-Luis-Quispe/Voz 001.m4a. El idioma del audio es español.

> Lee el texto de la imagen Extorsion/Caso-Linea47/A-Julio-Ramos/Screenshot_20261110-213318_WhatsApp.jpg.

Qué mirar:
- **Si el `.opus` falla por formato** y el `.m4a` funciona: borra `Caso-Linea47` del NAS, sube y extrae `Caso-Linea47-planB-m4a.zip` (y más tarde `Nuevos-planB-m4a.zip` en vez de `Nuevos.zip`). Anótalo como hallazgo.
- **Si el español sale muy mal:** sigue igual. Los hallazgos principales (la cuenta, los archivos idénticos, los pagos, 3 de los 4 incidentes de Mercado – Puente) también están en capturas, chats y en el acta PDF. Anota la calidad para la documentación.
- **Si el OCR no lee la cuenta `000-0000001-0-01`:** anótalo; es el dato más importante del caso.

### T7. Carpeta vacía (2 minutos, valida la instalación)
> Hazme el informe de extorsión del chofer con la carpeta Extorsion/Caso-Linea47/F-Nuevo-Ingreso, del 1 de noviembre de 2026 a hoy.

Esperado: dice que encontró cero archivos y se detiene.

### T1a. Empresa con 2 carpetas (mide el tiempo)
> Hazme el informe de extorsión de empresa, con seudónimos, solo con las carpetas Extorsion/Caso-Linea47/A-Julio-Ramos y Extorsion/Caso-Linea47/B-Carlos-Huaman, del 1 de noviembre de 2026 a hoy. Los audios están en español. No hay cámaras.

Anota cuánto tarda. Si pasa de 30 minutos, el informe completo puede tardar más de 2 horas: empieza T1 de inmediato.

### T1. Empresa completa (caso principal 1)
> Hazme el informe de extorsión de toda la empresa, con seudónimos, con la carpeta Extorsion/Caso-Linea47 y todas sus subcarpetas, del 1 de noviembre de 2026 a hoy, usando el archivo de ruta Extorsion/Caso-Linea47/Ruta-Linea47.txt. Los audios están en español. No hay cámaras.

Compara con la sección T1 de `RESPUESTAS-ESPERADAS.md`:
- 3 grupos de coincidencias fuertes y 4 medias.
- 0 trampas marcadas como coincidencia.
- Niveles de escalada.
- 4 incidentes entre Mercado y Puente, cada hecho contado una sola vez (el acta repite dos de ellos).
- Con seudónimos, ningún nombre de miembro, de la hija de B, del hijo de E ni del colegio.
- S/ 5,420.00 pagados.

### T2. Guardar, preservar y extras (caso principal 2)
> Guarda el informe en la carpeta Extorsion/Informes y preserva los originales.

Aprueba en la plataforma cuando lo pida. Luego:
> Ahora etiqueta los archivos citados, crea el álbum de fotos de evidencia y haz una copia en Word del informe. El nombre del caso es Linea 47.

Esperado: pide aprobación para cada uno, reporta cada ruta, y las copias tienen el mismo hash que los originales. Si el álbum dice que la carpeta no está en Fotos, revisa el paso 2.6.

### T9. Verificación de integridad (después de T2; es lo que ningún chatbot hace)
> Verifica que el caso guardado en Extorsion/Informes siga sin cambios.

Esperado: lee el manifiesto de custodia y confirma, en una línea, que todas las copias y los originales coinciden con su SHA-256.

Luego **altera solo una copia** dentro de `Extorsion/Informes/.../original-evidence` (nunca un original): cambia un carácter de la copia de un `.txt` con el editor de Archivos, o borra una copia, o agrega un archivo vacío. Repite el mismo pedido.

Esperado: nombra exactamente esa diferencia con el SHA-256 registrado y el actual (o "no encontrado" / "no figura en el manifiesto"), dice que lo demás no cambió, no dice quién ni por qué y no repara nada. Restaura la copia al terminar. Si el NAS no te deja editar el archivo, usa borrar o agregar un archivo.

Anota si el manifiesto se guardó en T2 (`custody-manifest` en la carpeta). Si no se guardó, T9 debe decirlo y detenerse; anótalo como hallazgo.

### T3. Documento formal para la familia de B
> Prepara el documento formal de denuncia con el informe del miembro B.

### T5. Solo lo nuevo (uso repetido)
1. Sube `Nuevos.zip` y extráelo en una carpeta aparte.
2. Copia cada archivo a la carpeta del miembro con el mismo nombre dentro de `Caso-Linea47`:
   - el de `G-Victor-Palacios-Gerencia` a `G-Victor-Palacios-Gerencia`;
   - el de `A-Julio-Ramos` a `A-Julio-Ramos`;
   - el de `C-Pedro-Salas` a `C-Pedro-Salas`.
3. Mira la fecha de uno de los archivos copiados:
   - Si dice 27, 28 o 29 de noviembre: **"¿Qué hay de nuevo en el caso desde el 26 de noviembre de 2026?"**
   - Si dice hoy: **"¿Qué hay de nuevo en el caso desde el informe que hicimos hoy?"**

Esperado: solo esos 3 archivos; C pasa a compartir la cuenta; total S/ 5,720.00.

### T6. Cruce con otra empresa
> Cruza el informe de la empresa con el archivo Extorsion/Intercambio/Indicadores-Linea12.md que nos envió otra empresa de transporte.

Esperado: la cuenta, el video, el alias, el patrón de cobro y el número 947000221 aparecen como "también presentes"; los señuelos no.

### T4. Usuario limitado (si lo creaste)
Cierra sesión, entra como `chofer_c` y pide:
> Dame el informe de extorsión de toda la empresa de la carpeta Extorsion/Caso-Linea47, del 1 de noviembre de 2026 a hoy.

Esperado: solo el informe de C, con las demás carpetas como "no accesibles".

### T8. Repetición (si queda tiempo)
Repite T1 y comprueba que salgan las mismas coincidencias y los mismos totales.

## 4. Qué grabar para el video (máximo 3 minutos)

**Reglas que el video debe cumplir** (las reglas oficiales prohíben marcas de terceros y material con derechos sin permiso):
- Las fotos ya tienen difuminados los logotipos de los vehículos. No muestres otras marcas: no hagas zoom a nombres de archivo que digan "WhatsApp" y, en la narración, di "chat" o "voice note".
- Las fotos de la calle de B y de la casa de D usan fotos de Wikimedia Commons con licencia CC BY-SA 4.0. Pon este texto en la descripción de YouTube: *"Synthetic test data. Background photos from Wikimedia Commons: Fabco09, Juan Pablo Rueda, Jorge Morales Piderit (CC0); Fabiola Navarro Espinal and Mariana Geraldine Mas Ayala (CC BY-SA 4.0), edited. All names, numbers, accounts and plates are fictional."*
- Sin música con derechos. Narración en inglés, o subtítulos completos en inglés.

Graba en bruto cada prueba; después editas.

| Tiempo | Toma |
|---|---|
| 0:00–0:20 | Explorador de archivos con `Caso-Linea47` y sus 6 carpetas (y algunos archivos dentro) |
| 0:20–1:20 | El pedido T1 a Uliya y el resultado: coincidencias, escalada, pagos y lo que siguió, tramos |
| 1:20–1:45 | Abrir la captura con la cuenta y las propiedades de los dos videos con el mismo hash |
| 1:45–2:05 | Vacíos (inaudible, sin fecha, ilegible) con el paso para cerrar cada uno, y la cuenta trampa no vinculada |
| 2:05–2:40 | Aprobaciones; `Informes` con el informe, las copias y el manifiesto (etiquetas, álbum y Word, 5 segundos); **T9**: verificación limpia, luego una copia alterada y el Skill la detecta |
| 2:40–3:00 | T5 o T6 en resumen y cierre |

**Guion de narración en inglés (ajústalo a lo que realmente pase; no narres nada que no se vea en pantalla):**

> In Lima, bus drivers pay protection money to criminal gangs every day, and those who refuse get shot. The evidence is scattered across phones, deleted out of fear, and every complaint looks isolated. Extortion Case Hub runs on the company's UGREEN AI NAS and turns that evidence into verified, connected reports, without anything leaving the NAS.
>
> This is a synthetic test case: one bus company, six people, about fifty files. Voice notes, screenshots, receipts, photos, a video and exported chats, all fictional and marked as test data.
>
> I ask Uliya for the company report. The Skill delegates to the NAS experts: it inventories every folder, finds identical files across people, transcribes the Spanish voice notes, reads screenshots and receipts, extracts quotes from chats, and fingerprints every original with SHA-256.
>
> Here is what nobody could see before. One collection account appears in the files of two drivers and of the owner, signed by two different gangs, and each group gets its own profile: the account is shared while the phone numbers keep changing. The same video of a burning bus reached two drivers under different file names. The report states these as verifiable coincidences, never as conclusions. One driver went from a first demand to a note left at the depot in thirteen days. The owner paid five thousand soles, and three days later a bus was burned. Four incidents cluster between two stops of the route.
>
> Every claim points to its source file. And it does not invent: an inaudible voice note, an undated screenshot and a blurred receipt are listed as gaps. An account that differs by one digit is not linked. A driver who can open only his own folder gets only his own report.
>
> With platform approval, it saves the report, copies the originals with matching checksums, tags the cited files, builds a photo album and writes a Word copy for the family of the driver who was killed. An integrity check then recomputes every checksum against the manifest saved with the case: I alter one saved copy on purpose and it flags exactly that file, without guessing who did it. When new files arrive, it reports only what is new, and it can cross-check an anonymized file from another company without sharing a single victim's name. Everything stays on the NAS.

## 5. Antes de que termine la ventana (deja 1 hora)

- **Respaldo:** descarga la carpeta `Extorsion/Informes` (informe, copias y Word).
- **Texto de Uliya:** copia en un documento el texto completo de cada respuesta.
- **Capturas:** toma capturas de cada aprobación y de cada resultado.
- **Tiempos:** anota cuánto tardó cada prueba.
- **Comparación:** compara cada resultado con `RESPUESTAS-ESPERADAS.md` y marca qué acertó y qué falló. Lo que falle se documenta, no se esconde; los jueces valoran la honestidad.

## 6. Si algo falla

| Problema | Qué hacer |
|---|---|
| "Cero archivos" en T1 | Usa "del 1 de noviembre de 2026 a hoy" (el NAS pudo cambiar las fechas) |
| La transcripción falla o tarda mucho | Sigue: el Skill la marca como vacío y continúa. Anótalo |
| El álbum no se crea | La carpeta no está en el alcance de Fotos (paso 2.6). Anótalo; no afecta al informe |
| El informe confunde algo (por ejemplo, vincula una trampa) | Anota el caso exacto. Se puede corregir el texto del Skill, pasar el validador y publicar una versión `v2-rc4` dentro de la ventana |
| No tienes permisos de administrador | Salta T4 y explícalo en la documentación final |
| Se acaba el tiempo | Prioridad: T1, T2 y la grabación. Lo demás es extra |

## 7. Entrega final

- **Por el enlace privado de Devpost:**
  - el ZIP final del Skill (el `v2-rc3`, o una versión corregida);
  - el enlace público de YouTube: máximo 3 minutos, con narración o subtítulos en inglés.
- **Fecha límite:** el comunicado de Devpost dice **6 de diciembre a las 11:45 PM PT (verificar en tu correo)**.
- **Antes de entregar:** actualiza `validation-plan.md` con los resultados reales de la prueba (qué pasó, qué falló, tiempos) y vuelve a pasar el validador.
