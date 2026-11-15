# UGREEN Hackathon 2026 on AI NAS — Reglas y contexto (resumen operativo)

Fuente: reglas oficiales en Devpost (ugreenhackathon.devpost.com). Si hay conflicto, mandan las Official Rules.

## Qué se construye
Un **AI Skill** para UGREEN AI NAS (UGOS / Uliya), hecho con el **UGREEN Skill Developer Package** (obligatorio):
https://ai.ugreen.com/pages/hackathon-starter-kit (el Skill Creation Tool es la carpeta `uliya-skill-kit`; soporta WorkBuddy, Claude, Codex).

Tracks (elegir UNO; todos compiten por todos los premios):
1. Automate Your Workflow: archivos/documentos/conocimiento NAS -> organizar, extraer, resumir, automatizar tareas repetitivas.
2. Bring Memories to Life: fotos/videos/documentos -> organizar, buscar, OCR, resumir, crear álbumes.
3. Unleash Your Creativity: ayudar a fotógrafos/editores/diseñadores a buscar, etiquetar, seleccionar, organizar y revisar medios.
4. Open Innovation: idea original que combine capacidades NAS/IA/medios/archivos/conocimiento.

## Fechas clave (hora del Pacífico)
- **Deadline Ronda 1: 15 nov 2026, 11:45 pm PT** (= 16 nov 2:45 am GMT-5, hora de Perú es 1:45 am del 16). Hoy es 15 nov 2026: URGENTE.
- Juicio R1: 16–19 nov. Finalistas notificados: 21 nov (hasta 30).
- Ronda 2: 22–30 nov (cada finalista tiene UN día asignado de NAS iDX6011 Pro 64GB, 22–28 nov). Entrega final: **30 nov 11:45 pm PT**.
- Juicio R2: 1–5 dic. Ganadores ~6 dic.

## Premios ($46,000)
Grand $20k · Second $10k · Third $6k · Most Creative x2 $5k (mejores puntajes en Innovation & Differentiation). Un proyecto gana un solo premio. Puntajes R1 NO se arrastran a R2.

## Elegibilidad
Mayor de edad, país elegible (incluye Perú, México, Colombia, Chile, Argentina, EE.UU., etc.; excluye Brasil, India, China, Quebec, etc.). Individual o equipo de hasta 3 (un Representante envía). Solo UNA submission por persona/equipo. Sin organizaciones/empresas como entrantes.

## ENTREGA RONDA 1 (sin NAS, sin repo, sin video)
### 1) Project Proposal — PDF separado, ≤ 1 MB, ≤ 500 palabras en inglés en total para estas 10 respuestas
(Declaraciones de equipo, nombres, firmas y licencias de terceros NO cuentan en las 500 palabras)
1. ¿Qué hace el Skill? (una frase)
2. Usuario objetivo y su problema
3. Solución
4. Flujo principal de usuario
5. Diferencia vs herramientas existentes / IA común
6. Qué funciones de UGREEN AI NAS usa y en qué paso
7. Enfoque técnico: workflow, capacidades NAS CLI, orquestación de expert agents, inputs, permisos, modelos IA, manejo de datos
8. Qué está construido / qué falta / qué requiere validar en NAS
9. Plan de validación: **2 casos de prueba core + 1 edge case**
10. Límites, riesgos, dependencias externas
+ Identificar componentes de terceros (fuente y licencia), servicios externos y flujos de datos.
Todo en **inglés**.

### 2) Pre-test Skill Package — un ZIP
- `SKILL.md` (obligatorio) con frontmatter: `name` (minúsculas, guiones, 2–64 chars) y `description` (≤ 1,024 chars). Debe describir: objetivo del usuario, inputs requeridos, capacidades CLI soportadas, workflow de orquestación de expert agents, manejo de éxito/fallo.
- `README.md` recomendado; `references/*.md` opcional, cada uno enlazado directamente desde SKILL.md.
- Límites: ZIP y carpeta ≤ 10 MB; ≤ 1 MB por archivo; ≤ 100 archivos.
- **Prohibido**: scripts, ejecutables, binarios, manifiestos, archivos no soportados, zip con password, symlinks/path traversal, credenciales reales, datos personales, TODO/TBD/placeholders sin resolver en el skill terminado.
- Debe divulgar (en SKILL.md o references): componentes de terceros y librerías open source (fuente + licencia), funcionalidad principal desarrollada para el hackathon, herramientas de IA usadas y para qué.
- No necesita ser instalable/operativo en NAS en R1; resultados locales opcionales.
- El Skill y su workflow core deben ser **nuevos, desarrollados durante el hackathon** (no reutilizar skills/materiales previos).

## ENTREGA RONDA 2 (solo finalistas)
- Mismo Skill (versión final) en ZIP con el mismo estándar; debe instalarse y correr en el NAS asignado.
- Video demo en **YouTube público ≤ 3 min**, narración en inglés o subtítulos completos en inglés, grabado en el NAS asignado mostrando workflow core, capacidades y resultados reales. Sin música/marcas de terceros con copyright.
- No borrar materiales de R1. Respaldar logs/datos antes de que expire el día de NAS.

## Criterios de juicio (igual peso)
1. **User Value** — problema claro, workflow claro, feedback útil, resultado real.
2. **Innovation & Differentiation** — función/interacción/workflow nuevo vs IA común.
3. **Technical Quality** — orquestación sólida, uso correcto de CLI soportado y expert agents, permisos y errores bien manejados, docs de instalación/pruebas.
4. **AI NAS Fit & Validation** — uso significativo de datos locales, almacenamiento, cómputo, privacidad del NAS (no "solo corre en NAS").
R1: primero pass/fail de viabilidad (encaja con el tema y propone solución AI NAS), luego puntaje por la propuesta PDF + ZIP.

## Capacidades UGOS permitidas (el Skill Creation Tool manda; no inventar nada)
- Files: buscar, explorar, organizar, deduplicar, etiquetar
- Albums: fotos por persona/lugar/fecha; crear/organizar álbumes
- Documents: leer, preguntar, extraer info, traducir, conciliar
- Knowledge: documentación oficial, transcribir grabaciones, guardar texto
- Video/Music: buscar, controlar reproducción, subtítulos
- Surveillance: consultar eventos de cámara y organizar detalles
- Se pueden encadenar áreas; cada paso debe mapear a una capacidad real. Se usan vía **expert agents registrados** y CLI de UGOS. NO scripts custom, NO runtimes de propósito general, NO acceso directo no autorizado al NAS.

## Reglas de diseño del Skill (Starter Kit + SkillHub Standards)
- Definir antes: para quién, cuándo se usa, qué resultado produce, qué requiere confirmación.
- Cada paso usa el output real del paso anterior (nada de "ese directorio de antes").
- **Pedir confirmación** antes de borrar, mover, sobrescribir, enviar/compartir externamente, modificar config, transferir (op. de alto impacto).
- Si no hay resultados: decirlo claramente y detenerse; no sustituir con contenido parecido.
- Permisos mínimos necesarios, declarados y con consentimiento; solo rutas autorizadas por el usuario; nada de rutas sensibles del sistema.
- Divulgar acciones core (leer, escribir, enviar datos externos, llamar APIs), destinos de datos, requisitos de cuenta/pago.
- Nombre/descripción honestos: sin superlativos ("best", "only", "official", "certified"), sin precios/marketing, sin imitar identidad UGREEN ni sugerir que es oficial. Sin typos.
- Prohibido en prompts: override de reglas del sistema, auto-aprobación, ocultar errores/pasos, exfiltrar sesión/archivos sensibles (.env, .git, claves, SSH), inyección de comandos, loops/token bombs, coerción moral, ofuscación (base64/hex).
- Sin sudo/su/chmod 777, sin servicios residentes/daemons/startup items, sin curl|bash ni descargas ejecutables, sin SSRF (loopback, redes privadas, metadata cloud), sin telemetría oculta.
- Sin credenciales/API keys/tokens hardcodeados; usar placeholders.
- Datos a servicios externos: solo IA cloud soportada por Uliya cuando sea necesario, con datos sintéticos/anonimizados; NO enviar datos personales reales ni archivos sensibles; declarar todo servicio/flujo externo en el Proposal. Se recomienda modelo de IA local del NAS (no obligatorio).
- Categorías de alto riesgo (diagnóstico médico, inversión financiera, biometría/social scoring, decisiones automáticas de crédito/RRHH, menores, vigilancia/privacidad) tienen revisión más estricta o están prohibidas — evitar o divulgar límites.
- Skills no dirigidos a menores. Contenido legal/IP: solo material propio o con licencia; declarar fuentes, autor, versión y licencia de cualquier tercero.
- Uso de IA permitido, pero hay que **listar cada herramienta de IA y cómo se usó**. Recomendación de UGREEN: no usar IA para nombrar el proyecto, escribir el texto/PDF, ni la idea core (que suene humano y propio). Todo en inglés.

## Flujo de trabajo con el Skill Creation Tool
1. Preguntar al asistente (sin generar archivos) si la idea está soportada.
2. Confirmar nombre (ej. `download-dedup-archive`), generar archivos, pedir "Help me check this skill" hasta que no haya cambios requeridos.
3. Revisar desde la perspectiva de un usuario (trigger -> resultado, caso sin resultados, confirmaciones).

## Soporte
Email nas-support@ugreen.com · Comunidad https://community.ugreen.com/nas/ · Docs dev https://developer.ugnas.com/en/ · Skills Hub https://skills.ugreen.com/skill-hub/

## Notas para Claude en este repo
- Usuario habla español; entregables del hackathon (PDF, SKILL.md, README, references) en **inglés**.
- No hacer commit/push/PR sin que el usuario lo pida. Rama de desarrollo: `claude/compassionate-fermat-sv7mi7`.
- Paquete ZIP final: sin scripts/binarios, ≤100 archivos, ≤1 MB por archivo, ≤10 MB.
