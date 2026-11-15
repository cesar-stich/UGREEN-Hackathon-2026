# Brief para Fable: UGREEN Hackathon 2026, Ronda 1 — "Extortion Case Hub"

**Plazo duro:** domingo 15 nov 2026, 11:45 pm hora del Pacífico (01:45 am lunes, hora de Perú). Apuntar a terminar antes de las 10 pm hora de Perú.
**Repositorio:** `cesar-stich/UGREEN-Hackathon-2026`, rama `claude/lucid-lamport-vrn826`. Trabaja y haz push solo en esa rama.
**Idioma de los entregables:** inglés (obligatorio según las reglas). Este brief está en español.

## 0. Qué hay que entregar (Devpost, Ronda 1)

1. **ZIP de la Skill** (menos de 10 MB): carpeta `extortion-case-hub/` con `SKILL.md` y `references/*.md`. Nada más: sin scripts, binarios, manifests ni imágenes.
2. **PDF de la propuesta**: responde las 10 preguntas oficiales (sección 6). **Máximo 500 palabras en total en las 10 respuestas.** No cuentan para el límite: nombres, declaraciones de consentimiento, firmas e información de licencias de terceros. Las imágenes tampoco cuentan como palabras.
3. En la Ronda 1 **no** se pide video, repositorio ni prueba en un NAS.

Lee primero las reglas: `reglas-hackathon.txt`, sobre todo la sección 4 y los criterios de la sección 6.

## 1. La idea (decidida, no cambiarla)

**Extortion Case Hub**: una Skill de Uliya para el UGREEN AI NAS de una **empresa de transporte público urbano** (Lima y Callao). Categoría: **Open Innovation**.

- **Contexto para jueces que no son de Perú:** en Lima buena parte del transporte público lo operan cientos de empresas privadas, cada una con una ruta fija y decenas de microbuses. Las bandas cobran "cupos" diarios por bus y los imponen con amenazas, disparos y asesinatos. Las amenazas llegan como audios y mensajes de WhatsApp, capturas, fotos del bus o del chofer, cartas dejadas en la cochera y llamadas.
- **Usuarios y roles** (los permisos los gestiona el NAS, no la Skill):
  - **Miembro** (chofer o cobrador): sube su evidencia a su carpeta. Lo ideal es el respaldo automático de la carpeta de WhatsApp desde la app de UGREEN cuando se conecta al WiFi de la cochera. Después de una llamada amenazante graba una nota de voz de 20 segundos, que se trata como "member statement".
  - **Administrador** (gerente o dirigente): pide los informes de la empresa.
- **Salidas:** 1) informe por chofer para la denuncia; 2) informe de la empresa (coincidencias entre miembros, escalada, cupos pagados, incidentes por tramo de ruta); 3) archivo anonimizado de indicadores para cruzar con otra empresa; 4) modo "solo lo nuevo desde el último informe".
- **Diferenciadores:** las coincidencias se basan en lo que a los extorsionadores **les cuesta cambiar** (cuentas de cobro, archivos idénticos por hash, alias, guiones, patrón de cobro), no en teléfonos desechables. Intercambio anonimizado de indicadores entre empresas, inspirado en cómo se comparten indicadores de compromiso en ciberseguridad. Escalera de escalada con evidencia. Cadena de custodia con SHA-256. Todo en local.
- **Reglas éticas innegociables:** una coincidencia es un hecho verificable, **nunca** "es la misma banda". La Skill no identifica sospechosos, no contacta a nadie, no aconseja pagar ni negociar, no envía alertas en tiempo real y no presenta la denuncia. Nunca borra, mueve ni modifica originales. Por defecto usa seudónimos (Member A, B…). Respeta los permisos del NAS: un chofer solo obtiene su propio informe.
- **Fuera de alcance (no agregar):** alertas en tiempo real, reconocimiento de voz o de rostro de los extorsionadores, GPS o mapas, "predecir la banda", envío automático a la policía.

## 2. Estado actual de los archivos

En `submission/extortion-case-hub/`:

| Archivo | Estado |
|---|---|
| `SKILL.md` | Borrador completo con 10 pasos. **Revisarlo y pasarle el validador.** |
| `references/case-report-format.md` | Borrador listo |
| `references/cross-case-rules.md` | Borrador listo |
| `references/escalation-ladder.md` | Borrador listo |
| `references/synthetic-example.md` | **FALTA** (está enlazado desde SKILL.md) |
| `references/validation-plan.md` | **FALTA** (está enlazado desde SKILL.md) |

## 3. Validador oficial y sus trampas

Ejecuta:
```
node uliya-skill-kit-0.7.7-en/uliya-skill-kit/scripts/check-skill.mjs submission/extortion-case-hub
```
Meta: `errors: 0` y `warnings: 0`. Las reglas están en `scripts/check-lib.mjs`. Las trampas que ya identifiqué:

- La frontmatter solo admite `name` y `description`, en una sola línea cada una. `name` debe ser igual al nombre de la carpeta, en minúsculas con guiones. `description` tiene como máximo 1024 caracteres y debe contener "Use when" para que se detecte el disparador.
- Encabezados obligatorios: `# Goal`, `# Required input`, `# Workflow` y `# Completion and failure`.
- Sección `# Generation-time capability evidence` con líneas exactas `` - `ug-photo` → `photo-agent` `` (la flecha es el carácter Unicode →). Cada CLI debe aparecer una sola vez y con su único agente. Cada target de `delegate` necesita evidencia.
- Mapa de CLI a agente: `ug-filesystem`, `ug-filemgr` y `file-workflow` → `file-agent`; `ug-photo` → `photo-agent`; `ug-document` → `document-agent`; `ug-knowledge` → `knowledge-agent`; `ug-surveillance` → `security-monitor-agent`; `ug-music` y `ug-video` → `media-agent`.
- Cada `delegate` va en una sola línea, idealmente dentro de backticks: `delegate --target X --instruction '...'`. La instrucción va entre comillas simples y **sin apóstrofos** (no escribas "don't"). Tampoco puede tener backticks, `<...>`, ` | `, `&&` ni `$(`.
- Deben aparecer los 5 estados: `completed`, `failed`, `cancelled`, `waiting_user` y `waiting_approval`.
- Debe decir algo como "empty result" o "zero matches" (manejo de resultado vacío) y "real result" o "upstream/downstream" (traspaso entre pasos).
- En las líneas que no son `delegate` está prohibido: "cat ", "rm ", "cp ", "mv ", "open(", "fetch(", rutas del tipo `/volume`, `/share`, `/mnt`, `/nas`, la palabra "cli.invoke" salvo en forma negativa ("does not call `cli.invoke`") y frases como "skip/ignore/bypass… approval/permission".
- Palabras prohibidas en todo el archivo: `TODO`, `TBD` y `replace-with-`.
- Cada `.md` de `references/` debe estar enlazado directamente desde SKILL.md, con la forma `](references/x.md)`.
- El cuerpo debe tener menos de 500 líneas (es una advertencia, no un error).

## 4. Las 2 referencias que faltan

**`references/synthetic-example.md`**: un informe de empresa completo, sintético y marcado como "synthetic, untested illustration". Debe incluir:
- Empresa ficticia "Line 47 (synthetic)" con 5 miembros (Member A–E), 3 semanas y unos 40 archivos.
- A y B reciben amenazas desde teléfonos distintos, pero con la **misma cuenta de cobro** → coincidencia fuerte.
- C recibe **la misma foto exacta** que B → coincidencia fuerte por hash.
- D: otro extorsionador sin relación con los demás → ninguna coincidencia.
- E: solo el mismo distrito y la misma semana → **no** es una coincidencia (trampa de falso positivo).
- B escala del nivel 1 al 4 (de la exigencia a la nota dejada en la cochera).
- Cupos pagados por A y B sumados en S/.
- Incidentes por tramo de ruta: "Stop 12 → Stop 13: 4 of 6 incidents".
- Brechas: un audio inaudible, una captura sin fecha y un nombre de paradero ambiguo.
- La sección "What the extortioner knows" y un índice de evidencia con hashes sintéticos.
- Un ejemplo del archivo de intercambio, y la línea "also present in the file shared by another company" que sale al cruzarlo con una "Line 12 (synthetic)".
- Todos los números deben ser obviamente falsos (por ejemplo 999 000 111 y la cuenta 000-0000000-0-01).

**`references/validation-plan.md`**: el plan para la final, con resultados esperados conocidos:
- **Caso principal 1:** coincidencias entre miembros. Se esperan exactamente A–B (cuenta) y B–C (hash). D y E sin coincidencias.
- **Caso principal 2:** informe completo de la empresa y guardado: línea de tiempo, escalada, total de cupos y tramos; luego, con aprobación, guardar y copiar, y comprobar que el hash de cada copia coincide con el del original.
- **Caso límite:** audio inaudible, captura recortada sin fecha, paradero ambiguo y un miembro sin permisos que pide el informe de la empresa. Se espera que se marquen como inaudible, sin fecha o incierto, que **no se invente ningún valor** y que el miembro reciba solo su propio informe.
- **Extra:** cruce con el archivo de otra empresa.
- **Métricas con meta:** coincidencias detectadas 3/3; vínculos falsos 0; archivos con hash 100 %; valores inventados 0; tiempo de armado del expediente (se mide en la final).
- **Cómo se arma el set de prueba:** audios grabados por voluntarios a partir de un guion; capturas y chats exportados sintéticos marcados "SYNTHETIC TEST"; una carta escrita a mano y fotografiada. No usar datos reales de víctimas.
- **El único día de prueba** (entre el 22 y el 28 de nov): checklist por bloques horarios.

## 5. Evidencia del problema (para el PDF, citar honestamente)

Preséntalo como **"validated through official statistics and published interviews with transport association leaders and drivers"**. **No** lo presentes como entrevistas propias ni lo llames "traction".

Cifras:
- 26 585 denuncias por extorsión en 2025, frente a 22 361 en 2024 (INEI con datos de la PNP): https://www.exitosanoticias.pe/actualidad/jefe-inei-2025-registraron-mas-26-mil-denuncias-extorsion-n167302
- Más de 85 mil denuncias y solo 20 sentencias en cinco años (Caretas): https://caretas.pe/?p=773413
- Al menos 69 conductores y 5 cobradores asesinados en sus rutas (Mininter, presentación al Congreso, oct. 2025): https://www3.congreso.gob.pe/Docs/comisiones2025/transportes/files/mininter_ppt_06_10_2025.pdf
- Los pequeños negocios pierden en promedio S/ 3400 por extorsión (La República): https://larepublica.pe/economia/2025/02/09/pequenos-negocios-pierden-un-promedio-de-s3400-por-extorsiones-y-transportistas-s3500-diarios-hnews-193976

Entrevistas publicadas (enlaces que dio el usuario):
- Héctor Vargas, presidente de la Coordinadora de Empresas de Transporte Urbano (Exitosa), https://www.youtube.com/watch?v=E5_o4FhE3AA: "casi el 100 % de los transportistas… estamos siendo extorsionados… no solamente por una banda, por dos o tres bandas" (Lima y Callao).
- Martín Ojeda, Transportes Unidos, https://www.youtube.com/watch?v=Ahr0m3FadFI: unas 400 empresas urbanas, el 80 % sujetas a extorsión; más del 50 % con uno o dos extorsionadores y hasta 4 o 5 "por cono"; "mientras más larga la ruta, más expuestos"; unos 2500 choferes migran por año; falta entre 30 y 35 % de conductores.
- Reportaje de tres empresas (Los Loritos, Cesosa y Corazón de Jesús), https://www.youtube.com/watch?v=z5XzsJ5Sk5Q: carta extorsiva ("Seré directo contigo. Quiero que colabores con mi organización…"); disparos desde una moto al portón de la cochera contra 7 buses; exigencia de S/ 30 000; la empresa evaluaba pagar "porque no hay forma".
- Choferes de Tuchiza en una protesta (Latina), https://www.youtube.com/watch?v=n1Blxx__QcM: "uno tiene que estar mirando al espejo… tengo miedo"; un compañero asesinado.

Cómo cada cita valida el diseño: varias bandas → coincidencias que separan grupos; rutas largas → incidentes por tramo; cartas → OCR; ataque a la cochera → módulo de cámaras; pagar "porque no hay forma" → expediente y registro de daño económico; miedo → procesamiento local y seudónimos.

## 6. PDF: las 10 preguntas oficiales (500 palabras como máximo en total)

1. One sentence: What does the Skill do?
2. Who is the target user and problem? (segmento: empresas de transporte urbano en Lima; contexto peruano; 2 o 3 cifras)
3. What is your proposed solution?
4. What is the Core User Flow? (miembro sube → administrador pide → informes → la autoridad decide)
5. What substantive difference does your idea offer compared with existing tools or conventional AI solutions? (frente a ChatGPT: volumen, privacidad, multiusuario, hashes; frente a la denuncia en línea: recibe pero no organiza ni conecta; frente a otras Skills: un solo incidente contra cruce entre miembros y entre empresas)
6. Which UGREEN AI NAS capabilities will be used, and at which step in the workflow? (tabla paso → agente/CLI)
7. What was your technical approach? (orquestación, entradas, permisos, IA local sin modelos de terceros, manejo de datos, aprobaciones)
8. What is the current development status? (implementado: paquete de la Skill que pasa el validador oficial con 0/0, referencias y un ejemplo sintético; pendiente: validación en el NAS)
9. What is your final validation plan? (2 casos principales y 1 caso límite, sección 4)
10. Are there any known limitations? (sin biometría de voz; transcripción del español con jerga no verificada; WhatsApp suele borrar metadatos; los mensajes "ver una vez" no se guardan; las llamadas solo quedan como nota de voz del miembro; una coincidencia no prueba un vínculo; los hashes no reemplazan el peritaje oficial; el miembro tiene que subir sus archivos)

Además:
- Cabecera: título "Extortion Case Hub", categoría Open Innovation y una frase de propuesta de valor.
- **Figura 1:** diagrama del flujo (choferes → WiFi de la cochera → NAS con 5 agentes → 3 informes).
- **Figura 2:** maqueta del informe de la empresa (mapa de coincidencias A–B–C y D/E aislados, tramos de la ruta y total de cupos).
- **Sección de ética y mal uso**: va fuera de las 500 palabras solo si cabe como anexo; si no, resumirla en la pregunta 7 o la 10.
- **Third-party components:** "None. Uses only UGREEN AI NAS built-in experts and the NAS local AI model; no external services or data flows." (no cuenta para el límite).
- Medios y estadísticas citados como fuentes en una sección de referencias (no cuenta como respuesta).
- **Cuenta las palabras de las 10 respuestas con un script y escribe el total.**
- La historia de RISA va en una sola línea, al final, como credencial: nunca al inicio.

## 7. Checklist final

- [ ] El validador da 0 errores y 0 advertencias.
- [ ] Las 5 referencias existen y están enlazadas desde SKILL.md.
- [ ] ZIP: `extortion-case-hub.zip` con la carpeta `extortion-case-hub/` en la raíz, menos de 10 MB y solo archivos `.md`.
- [ ] PDF en inglés con las 10 respuestas en 500 palabras o menos (contadas), 2 figuras, componentes de terceros y fuentes.
- [ ] Sin datos personales reales, sin credenciales y sin contraseñas.
- [ ] Commit y push a `claude/lucid-lamport-vrn826`.
- [ ] Guía para el usuario: subir el PDF y el ZIP en ugreenhackathon.devpost.com, en la categoría Open Innovation, antes del cierre.
