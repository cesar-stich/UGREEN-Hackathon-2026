# Guía del día de prueba en el NAS

Tu ventana: **del 2 de diciembre a las 20:00 PT (23:00 en Lima) al 3 de diciembre a las 19:00 PT (22:00 en Lima).** Las credenciales temporales llegan por correo cuando empieza la ventana. Mantén abierta tu sesión de UGREEN Cloud.

Lo que no esté confirmado en el NAS real va marcado **(verificar)**: los menús exactos de UGOS y de Uliya pueden variar.

---

## 1. Antes de que empiece (hoy)

Descarga de la rama `claude/youthful-clarke-01jxqk` del repo:

| Archivo | Para qué |
|---|---|
| `submission/ronda2/extortion-case-hub-v2-rc1.zip` | El Skill que vas a publicar e instalar |
| `datos-prueba/paquetes/Caso-Linea47.zip` | El caso (6 carpetas de miembros, la carpeta vacía y la ruta) |
| `datos-prueba/paquetes/Intercambio.zip` | El archivo de indicadores de "Línea 12" |
| `datos-prueba/paquetes/Nuevos.zip` | Los 3 archivos del modo "solo lo nuevo" (se suben después) |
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
   - Sube `extortion-case-hub-v2-rc1.zip` y luego instálalo desde Uliya o desde Skill Hub en el NAS, siguiendo las instrucciones del correo **(verificar)**.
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
- 4 incidentes entre Mercado y Puente.
- S/ 5,420.00 pagados.

### T2. Guardar, preservar y extras (caso principal 2)
> Guarda el informe en la carpeta Extorsion/Informes y preserva los originales.

Aprueba en la plataforma cuando lo pida. Luego:
> Ahora etiqueta los archivos citados, crea el álbum de fotos de evidencia y haz una copia en Word del informe. El nombre del caso es Linea 47.

Esperado: pide aprobación para cada uno, reporta cada ruta, y las copias tienen el mismo hash que los originales. Si el álbum dice que la carpeta no está en Fotos, revisa el paso 2.6.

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

Graba en bruto cada prueba; después editas.

| Tiempo | Toma |
|---|---|
| 0:00–0:20 | Explorador de archivos con `Caso-Linea47` y sus 6 carpetas (y algunos archivos dentro) |
| 0:20–1:20 | El pedido T1 a Uliya y el resultado: coincidencias, escalada, pagos y lo que siguió, tramos |
| 1:20–1:45 | Abrir la captura con la cuenta y las propiedades de los dos videos con el mismo hash |
| 1:45–2:10 | Vacíos (inaudible, sin fecha, ilegible), la cuenta trampa no vinculada, el usuario `chofer_c` |
| 2:10–2:40 | Aprobaciones, la carpeta `Informes` con el informe, las copias, etiquetas, álbum y Word |
| 2:40–3:00 | T5 o T6 en resumen y cierre |

**Guion de narración en inglés (ajústalo a lo que realmente pase; no narres nada que no se vea en pantalla):**

> In Lima, bus drivers pay protection money to criminal gangs every day, and those who refuse get shot. The evidence is scattered across phones, deleted out of fear, and every complaint looks isolated. Extortion Case Hub runs on the company's UGREEN AI NAS and turns that evidence into verified, connected reports, without anything leaving the NAS.
>
> This is a synthetic test case: one bus company, six people, about fifty files. Voice notes, screenshots, receipts, photos, a video and exported chats, all fictional and marked as test data.
>
> I ask Uliya for the company report. The Skill delegates to the NAS experts: it inventories every folder, finds identical files across people, transcribes the Spanish voice notes, reads screenshots and receipts, extracts quotes from chats, and fingerprints every original with SHA-256.
>
> Here is what nobody could see before. One collection account appears in the files of two drivers and of the owner, signed by two different gangs. The same video of a burning bus reached two drivers from different numbers. The report states these as verifiable coincidences, never as conclusions. One driver went from a first demand to a note left at the depot in thirteen days. The owner paid five thousand soles, and three days later a bus was burned. Four incidents cluster between two stops of the route.
>
> Every claim points to its source file. And it does not invent: an inaudible voice note, an undated screenshot and a blurred receipt are listed as gaps. An account that differs by one digit is not linked. A driver who can open only his own folder gets only his own report.
>
> With platform approval, it saves the report, copies the originals with matching checksums, tags the cited files, builds a photo album and writes a Word copy for the family of the driver who was killed. When new files arrive, it reports only what is new, and it can cross-check an anonymized file from another company without sharing a single victim's name. Everything stays on the NAS.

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
| El informe confunde algo (por ejemplo, vincula una trampa) | Anota el caso exacto. Se puede corregir el texto del Skill, pasar el validador y publicar una versión `v2-rc2` dentro de la ventana |
| No tienes permisos de administrador | Salta T4 y explícalo en la documentación final |
| Se acaba el tiempo | Prioridad: T1, T2 y la grabación. Lo demás es extra |

## 7. Entrega final

- **Por el enlace privado de Devpost:**
  - el ZIP final del Skill (el `v2-rc1`, o una versión corregida);
  - el enlace público de YouTube: máximo 3 minutos, con narración o subtítulos en inglés.
- **Fecha límite:** el comunicado de Devpost dice **6 de diciembre a las 11:45 PM PT (verificar en tu correo)**.
- **Antes de entregar:** actualiza `validation-plan.md` con los resultados reales de la prueba (qué pasó, qué falló, tiempos) y vuelve a pasar el validador.
