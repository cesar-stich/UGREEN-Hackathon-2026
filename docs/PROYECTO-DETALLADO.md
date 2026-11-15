# Extortion Case Hub — documento detallado del proyecto

Documento de referencia en español con todo lo que se decidió, se construyó y falta por hacer para el **UGREEN Hackathon 2026 on AI NAS**. Los entregables oficiales (PDF, ZIP y textos de Devpost) van en inglés; este archivo es para uso interno.

> Fecha de redacción: 15 de noviembre de 2026. Todo lo que dice "no verificado" o "supuesto" es exactamente eso: no lo he podido comprobar.

---

## 1. Resumen en 30 segundos

- **Qué es:** una Skill de IA para el UGREEN AI NAS de una **empresa de transporte público urbano** (Lima y Callao). Convierte los audios, capturas, chats, fotos y capturas de pago de amenazas de extorsión ("cupos") que los choferes guardan en el NAS de la empresa en **informes verificables con hash**.
- **Salidas:** informe por chofer (para la denuncia), informe de empresa (coincidencias entre choferes, nivel de escalada, cupos pagados, incidentes por tramo de ruta), archivo anonimizado de indicadores para cruzar con otra empresa, y modo "solo lo nuevo".
- **Regla central:** una coincidencia es un **hecho verificable**, nunca la conclusión de que "es la misma banda". La Skill no identifica sospechosos, no contacta a nadie, no aconseja pagar y no presenta la denuncia.
- **Estado:** el paquete pasa el validador oficial (static-pass, 0 errores, 0 advertencias). **Nada se ha probado en un NAS real**, y en la Ronda 1 no se exige.
- **Categoría elegida:** Automate Your Workflow (ver sección 3.4).

---

## 2. El hackathon

### 2.1 Fechas (hora del Pacífico, PT)

| Etapa | Fecha |
|---|---|
| Registro y envío de la Ronda 1 | 22 oct 2026, 9:00 am → **15 nov 2026, 11:45 pm PT** (= 16 nov, 1:45 am hora de Perú) |
| Evaluación de la Ronda 1 | 16 nov, 12:00 am → 19 nov, 5:00 pm |
| Invitaciones a finalistas | 21 nov, 12:00 am (por correo, con credenciales, día de prueba y enlace privado de envío) |
| Envío de la Ronda 2 | 22 nov → 30 nov, 11:45 pm |
| Día de prueba en el NAS | un día entre el 22 y el 28 nov, de 12:00 am a 11:59 pm PT |
| Evaluación de la Ronda 2 | 1 dic, 10:00 am → 5 dic, 5:00 pm |
| Ganadores | alrededor del 6 dic, 2:00 pm |

### 2.2 Qué pide la Ronda 1

1. **PDF** que responde 10 preguntas, con un máximo de **500 palabras en total** en las 10 respuestas. Quedan fuera del conteo: nombres de miembros, declaraciones de consentimiento, firmas e información de licencias de terceros.
2. **ZIP** de la Skill inicial, de **menos de 10 MB**: `SKILL.md` obligatorio (con `name` en minúsculas con guiones, 2 a 64 caracteres, y `description` de hasta 1.024 caracteres) y, opcionalmente, archivos Markdown en `references/` enlazados directamente desde `SKILL.md`. **Sin scripts, ejecutables, binarios ni manifiestos.**
3. No se piden video, repositorio ni evidencia de ejecución en un NAS.
4. Todo en inglés.

### 2.3 Cómo se evalúa

Primero un filtro de pasa o no pasa (encaja con el tema y propone una solución razonable para el AI NAS). Después, cuatro criterios de **igual peso**:

| Criterio | Qué mira |
|---|---|
| User Value | Problema claro, flujo claro, respuesta útil, resultado significativo |
| Innovation & Differentiation | Algo sustancialmente distinto de las herramientas de IA y soluciones existentes |
| Technical Quality | Buena orquestación, uso adecuado de las CLI y los agentes expertos, manejo de permisos y errores |
| AI NAS Fit & Validation | Uso significativo de las capacidades del NAS (datos locales, almacenamiento, privacidad), no solo "correr en el NAS" |

- En la Ronda 1 no se necesita evidencia de ejecución; la falta de ella no baja el puntaje.
- En la Ronda 2 los puntajes de la Ronda 1 **no se acumulan**: ganan solo los puntajes de la Ronda 2.
- Desempate: gana quien tenga más puntaje en el primer criterio (User Value), y así sucesivamente.
- Hasta **30 finalistas**.

### 2.4 Premios

Oro US$ 20.000, plata US$ 10.000, bronce US$ 6.000 y dos premios "Most Creative" de US$ 5.000 (los dos puntajes más altos en Innovation & Differentiation entre los que no ganaron otro premio). Cada proyecto gana un solo premio.

### 2.5 Elegibilidad relevante

- Individuos mayores de edad o equipos de hasta 3 personas. Perú está en la lista de países permitidos.
- Se puede construir sobre una idea previa, pero la Skill y su flujo central tienen que ser nuevos, hechos durante el hackathon.
- Ninguna persona externa puede desarrollar el proyecto o crear los materiales de envío; sí se permite asistencia técnica general de la comunidad de UGREEN y herramientas de terceros con licencia.

---

## 3. Qué es una Skill de Uliya y qué se puede (y no se puede) hacer

### 3.1 Concepto

Una Skill **no es un programa**. Es un archivo `SKILL.md` de instrucciones que el asistente Uliya del NAS sigue. En él se describe un flujo y se delega el trabajo real a **agentes expertos registrados** con una orden de la forma:

`delegate --target <agente> --instruction '<tarea>'`

La Skill padre solo delega; **no ejecuta acciones del NAS por sí misma ni llama directamente a `cli.invoke`**, y no puede saltarse las aprobaciones.

### 3.2 Catálogo del kit (v0.7.7, 9 CLI y 84 acciones)

| Agente | CLI incluidas | Para qué sirve |
|---|---|---|
| `file-agent` | ug-filesystem, ug-filemgr, file-workflow | buscar, listar, hash SHA-256, copiar, etiquetar, duplicados |
| `photo-agent` | ug-photo | búsqueda de fotos, OCR, descripción de imágenes, álbumes |
| `document-agent` | ug-document | extraer, responder con citas, comparar, traducir, redactar |
| `knowledge-agent` | ug-knowledge | transcripción de audio, guardar notas, leer materiales |
| `security-monitor-agent` | ug-surveillance | cámaras, eventos, evidencia, rostros y placas |
| `media-agent` | ug-music, ug-video | música y video |

### 3.3 Límites que condicionaron el diseño

- No hay código propio: nada de Python, modelos propios ni cálculos numéricos pesados en el NAS.
- No hay envío de notificaciones ni alertas en tiempo real; la Skill solo responde cuando alguien le pide algo.
- No hay GPS ni mapas.
- No hay reconocimiento de voz de personas (la transcripción convierte voz en texto, no identifica quién habla).
- Las acciones que escriben necesitan aprobación de la plataforma; la conformidad en el chat no la sustituye.

### 3.4 Discrepancia sobre las categorías (no resuelta)

Las **reglas** nombran cuatro categorías: Automate Your Workflow, Bring Memories to Life, Unleash Your Creativity y Open Innovation. El **formulario de registro** mostraba otra lista: Automate Your Workflow, Understand Your Life, Unleash Your Creativity, Explore Your Imagination y Not sure yet. Solo "Automate Your Workflow" y "Unleash Your Creativity" coinciden.

Se eligió **Automate Your Workflow**, porque las reglas lo describen como organizar contenido, extraer información y simplificar tareas repetitivas. Si el formulario de envío del proyecto ofrece otra lista, hay que revisar si conviene cambiarlo; el PDF y el texto de Devpost dicen "Track: Automate Your Workflow".

---

## 4. Cómo se llegó a esta idea

### 4.1 Criterios de selección que fue dando el autor

1. Que resuelva un **dolor real y verificable**, no uno abstracto; descartar lo que una app común o un prompt ya resuelve.
2. **Poca dependencia** del Estado, la policía u otras instituciones (sin pedir cero dependencias).
3. **Poco esfuerzo del usuario**: nada que exija planificación o disciplina previa.
4. Que **aproveche muchas capacidades del NAS** a la vez.
5. Que los **datos de la demo** se puedan generar sin depender de nadie.
6. Que tenga **impacto real** (no problemas chicos como una obra o un cuarto en alquiler).
7. Que se enfoque en un solo segmento y se pueda explicar a jueces de otros países.

### 4.2 Ideas evaluadas y por qué se descartaron

| Idea | Motivo del descarte |
|---|---|
| Adaptación de RISA (salud) como RISA Home | El NAS no analiza números en series de tiempo; el autor prefería otro rubro |
| CoachSignal (deporte) | No le gustó el rubro |
| Heirloom Kitchen, Thesis Desk, Estate Finder, Family Translator, Class Recap | Muy imaginativas, ya existen o las resuelve un prompt |
| Pantallazos de pagos (Yape/Plin) | Dolor moderado; cada app ya muestra su historial |
| Alerta de marcaje (cámaras y placas) | Muy buena, pero conseguir datos de cámaras para la demo era el mayor riesgo |
| Documentos expuestos, radar de vencimientos | Menor impacto y cercanas a proyectos existentes |
| ObraLedger, cuartos en alquiler, cuaderno de fiados | Impacto chico |
| Mochila de emergencia digital | En Perú nadie la prepara; exige planificación |
| Cuidador de familiar con enfermedad crónica | Parecida a RISA y aprovechaba poco el NAS |

### 4.3 Idea elegida

**Extortion Case Hub.** Motivos: problema real y documentado; el usuario hace una parte controlable (reunir y ordenar evidencia) y no depende de que alguien actúe; usa cinco agentes del NAS; los datos de la demo se pueden generar (audios con voluntarios, capturas sintéticas); y **no se encontró ninguna Skill del concurso sobre extorsión** (revisión de más de 40 repositorios públicos al 15 de nov).

### 4.4 Evolución del diseño

1. Un solo caso por víctima → se agregó el **cruce entre casos** para que el NAS justifique su volumen.
2. Se corrigió una afirmación excesiva: **no se puede afirmar que son la misma banda**. De ahí la escala de fuerza de coincidencias y el lenguaje obligatorio de hechos verificables.
3. Los extorsionadores usan números desechables → el cruce se basa en **cuentas de cobro, archivos idénticos, alias y patrones de cobro**.
4. Se pasó a **un solo segmento**: transporte público urbano de Lima y Callao (con la nota de que el producto sirve a cualquier gremio).
5. Se agregó el **informe por tramo de ruta** a partir de nombres escritos de paraderos, **sin GPS**, y se descartaron las alertas en tiempo real.
6. Se agregó el **intercambio anonimizado** de indicadores entre empresas.

---

## 5. Diseño de la solución

### 5.1 Roles y flujo

| Rol | Hace | Ve |
|---|---|---|
| Miembro (chofer o cobrador) | Guarda su evidencia en su carpeta del NAS; graba una nota de voz tras una llamada | Su carpeta y su informe |
| Administrador | Pide los informes, decide qué guardar y qué compartir | Las carpetas que el NAS le permita abrir |
| Autoridades | Reciben el informe y las copias si alguien decide denunciar | Solo lo que se les entregue |

Configuración inicial (la hacen funciones nativas del NAS, no la Skill): una cuenta por miembro, una carpeta por miembro con permisos, respaldo automático del celular por el WiFi de la cochera y un archivo con la lista ordenada de paraderos de la ruta.

### 5.2 Los 10 pasos de la Skill

| Paso | Qué hace | Agente | Tipo |
|---|---|---|---|
| 1 | Inventario de archivos y duplicados exactos entre carpetas de miembros | file-agent | lectura |
| 2 | OCR y descripción neutral de capturas, fotos y notas | photo-agent | lectura |
| 3 | Transcripción de audios en español y de las notas de voz | knowledge-agent | lectura |
| 4 | Extracción con citas de chats exportados, documentos y archivo de ruta | document-agent | lectura |
| 5 | Eventos de cámaras de la cochera cerca de la hora del incidente (opcional) | security-monitor-agent | lectura |
| 6 | Registro de integridad: SHA-256 y metadatos de cada original | file-agent | lectura |
| 7 | Armado de informes (sin escribir en el NAS) | Skill padre | — |
| 8 | Borrador formal en español para la denuncia (opcional) | document-agent | requiere aprobación |
| 9 | Guardar el informe y copiar los originales con verificación de hash | knowledge-agent y file-agent | requiere aprobación |
| 10 | Exportar o cruzar el archivo de indicadores entre empresas | Skill padre y knowledge-agent | opcional |

### 5.3 Fuerza de las coincidencias

| Fuerza | Valor compartido |
|---|---|
| Fuerte | Archivo idéntico (mismo SHA-256) en dos o más carpetas; misma cuenta o billetera de cobro |
| Media | Mismo alias o nombre de grupo; misma frase poco común de al menos 6 palabras; mismo patrón de cobro (monto, frecuencia, día) |
| Baja | Mismo número de teléfono del extorsionador (nunca solo) |
| No es coincidencia | Mismo distrito, misma semana, palabras comunes |

Frase obligatoria en los informes: *"Matches are verifiable coincidences between files. They do not establish that incidents are connected or who is responsible; that assessment belongs to the police and the prosecutor."*

### 5.4 Escalera de escalada

1. Exigencia de dinero · 2. Presión personal (placa, ruta, familia, foto del chofer o del bus) · 3. Amenaza explícita de violencia · 4. Acto físico (disparos, nota o carta dejada, daño a un vehículo, herido). Cada nivel cita la frase o imagen que lo justifica y nunca predice ataques.

### 5.5 Reglas éticas y de seguridad

No acusa ni nombra sospechosos; no contacta a nadie; no aconseja pagar, negociar ni enfrentar; no envía alertas; no borra, mueve, edita ni renombra originales (solo copia); usa seudónimos por defecto; respeta los permisos del NAS (un chofer solo obtiene su informe); todo se procesa localmente; ante un peligro inmediato indica primero llamar a la policía o a emergencias.

### 5.6 Límites declarados

Sin biometría de voz ni rostro; calidad de transcripción del español con jerga no verificada; WhatsApp suele borrar metadatos; los mensajes de "ver una vez" no se guardan; las llamadas solo quedan como nota de voz del propio chofer; una coincidencia sugiere pero no prueba un vínculo (cuentas prestadas, números falsificados); los hashes apoyan pero no reemplazan el peritaje oficial; los choferes tienen que subir sus archivos; **se asume que la empresa tiene un NAS en la cochera** (supuesto de adopción, no un hecho observado).

---

## 6. Contenido del repositorio

```
reglas-hackathon.txt                         reglas oficiales
uliya-skill-kit-0.7.7-en/                    kit oficial (validador y catálogo)
docs/PROYECTO-DETALLADO.md                   este documento
submission/
├── README.md                                guía de envío y textos para Devpost
├── Extortion-Case-Hub_Round1-Proposal.pdf   PDF a subir
├── extortion-case-hub.zip                   ZIP a subir
├── extortion-case-hub/                      fuente de la Skill
│   ├── SKILL.md
│   └── references/
│       ├── case-report-format.md            formato de los 3 informes y normalización
│       ├── cross-case-rules.md              reglas de coincidencias y tramos de ruta
│       ├── escalation-ladder.md             escalera de escalada
│       ├── peru-context.md                  contexto del problema para lectores de otros países
│       ├── setup-and-roles.md               configuración del NAS y roles
│       ├── synthetic-example.md             ejemplo sintético completo
│       └── validation-plan.md               plan de pruebas con respuestas conocidas
└── proposal-src/                            script que genera el PDF (no va en el ZIP)
    ├── answers.py                           las 10 respuestas y su conteo de palabras
    └── build.py                             generador del PDF y de las dos figuras
```

---

## 7. Estado de los entregables

| Entregable | Estado |
|---|---|
| `SKILL.md` + 7 referencias | Hecho. Validador oficial: static-pass, 0 errores, 0 advertencias, sobre el contenido del ZIP |
| ZIP | Hecho. Unos 20 KB, solo archivos Markdown |
| PDF | Hecho. 2 páginas, 10 respuestas en **481 palabras** (conteo por espacios; 496 contando guiones como separadores), 2 figuras y declaración de componentes de terceros |
| Textos de Devpost | Hechos en `submission/README.md` (nombre, tagline, descripción con el contexto de Perú, etiquetas) |
| Envío en Devpost | **Pendiente: lo hace el autor** |

### 7.1 Cosas que revisar antes de enviar

1. **Nombre del autor:** el PDF dice "Individual entry". Se regenera con `python3 submission/proposal-src/build.py --entrant "Nombre"`. Si es un equipo, las reglas piden nombres y declaraciones de consentimiento.
2. **Citas de entrevistas:** se tomaron de transcripciones pegadas por el autor; los videos no se pudieron abrir. Revisar la frase de Héctor Vargas (entre comillas y traducida) y las cifras de Martín Ojeda.
3. **Cifra de Caretas** ("más de 85 mil denuncias y solo 20 sentencias en cinco años"): tomada del titular, no del artículo completo.
4. **Cifras de INEI** (26.585 denuncias en 2025 y 22.361 en 2024): tomadas de un reporte de prensa (Exitosa), no del INEI directamente.
5. **Declaración de IA:** el PDF dice que se usó un asistente de IA para redactar. Se puede quitar si el autor lo prefiere.
6. **Categoría:** ver sección 3.4.
7. **Conteo de 500 palabras:** la lista de fuentes se movió a una sola frase dentro de la sección de información de terceros, que las reglas excluyen del conteo. No está garantizado que un revisor la excluya.

---

## 8. Cómo regenerar y validar

```bash
# validar la Skill
node uliya-skill-kit-0.7.7-en/uliya-skill-kit/scripts/check-skill.mjs submission/extortion-case-hub

# contar las palabras de las respuestas
python3 submission/proposal-src/answers.py

# regenerar el PDF (requiere reportlab y poppler)
python3 submission/proposal-src/build.py --entrant "Nombre Apellido"

# regenerar el ZIP
cd submission && rm -f extortion-case-hub.zip && zip -r -X -q extortion-case-hub.zip extortion-case-hub
```

Reglas del validador que ya causaron errores o hay que recordar: el front matter solo admite `name` y `description` en una línea; la sección de evidencia usa la flecha `→` con las CLI entre backticks; cada `delegate` va en una sola línea con la instrucción entre comillas simples y sin apóstrofos, backticks, `<...>` ni barras verticales; deben aparecer los cinco estados (`completed`, `failed`, `cancelled`, `waiting_user`, `waiting_approval`); deben mencionarse el resultado vacío y el traspaso de resultados reales entre pasos; está prohibido `TODO`, `TBD` y `replace-with-`; la palabra `cli.invoke` solo puede aparecer de forma negativa; cada referencia debe estar enlazada desde `SKILL.md`.

---

## 9. Plan si pasa a la Ronda 2

1. **21 nov:** llega el correo con las credenciales, el día de prueba y el enlace privado.
2. **Antes del día de prueba:** preparar el conjunto de prueba sintético (cinco carpetas de miembros, unos 33 archivos y el archivo de ruta). Los audios los graban voluntarios leyendo un guion en español peruano, con una grabación inaudible a propósito. Todo lo demás se genera y se marca "SYNTHETIC TEST". No se usan datos reales de víctimas.
3. **Día de prueba (un solo día):** cuatro bloques: instalar y subir datos; caso principal 1 (coincidencias) y caso límite; caso principal 2 (informe completo, guardado y copia con hash); correcciones, repetición de lo que falle, grabación del video y respaldo de registros antes del reinicio.
4. **Qué debe verse:** dos coincidencias fuertes (cuenta compartida A–B e imagen idéntica B–C) y ninguna para D ni E; cero valores inventados en lo ilegible; el miembro con permisos limitados solo recibe su propio informe; cada copia con el mismo hash que su original.
5. **Video:** menos de 3 minutos, en YouTube, con narración o subtítulos en inglés, mostrando la Skill en el NAS de prueba. Sin música con derechos ni marcas de terceros.
6. **Entrega final:** paquete final de la misma Skill (mismo proyecto) hasta el 30 de nov, 11:45 pm PT.
7. **Conseguir tracción real** (una conversación con un gerente o dirigente de una empresa de transporte, aunque sea por mensaje) ayudaría en esa etapa; en la Ronda 1 no es necesario.

Métricas que se comprometen a medir: coincidencias planificadas detectadas (2 de 2 fuertes y 2 de 2 medias), falsos vínculos (0), archivos citados con hash (100 %), valores inventados ante entradas ilegibles (0) y copias cuyo hash coincide (100 %). La calidad de transcripción y el tiempo de armado se miden y se reportan, sin comprometer una meta.

---

## 10. Evaluación honesta de las posibilidades

**A favor:** nadie más trabajó este tema en lo revisado; problema real y bien documentado; encaja con los cuatro criterios; paquete validado; ejemplo y plan de pruebas concretos.

**En contra o inciertas:** jueces que no conozcan el contexto peruano (mitigado con `peru-context.md` y el texto de Devpost); supuesto de que la empresa tiene un NAS; tema sensible que puede preocupar (mitigado con salvaguardas); dependencia de la transcripción en español con jerga; no se sabe cuántos proyectos compiten y solo pasan 30. **No hay forma de asegurar que sea finalista.**

---

## 11. Fuentes

- INEI, vía Exitosa Noticias: 26.585 denuncias por extorsión en 2025 y 22.361 en 2024. https://www.exitosanoticias.pe/actualidad/jefe-inei-2025-registraron-mas-26-mil-denuncias-extorsion-n167302
- Caretas: más de 85 mil denuncias y solo 20 sentencias en cinco años. https://caretas.pe/?p=773413
- Mininter, presentación al Congreso (oct. 2025): al menos 69 conductores y 5 cobradores asesinados en sus rutas. https://www3.congreso.gob.pe/Docs/comisiones2025/transportes/files/mininter_ppt_06_10_2025.pdf
- La República: los pequeños negocios pierden en promedio S/ 3.400 por extorsión. https://larepublica.pe/economia/2025/02/09/pequenos-negocios-pierden-un-promedio-de-s3400-por-extorsiones-y-transportistas-s3500-diarios-hnews-193976
- Héctor Vargas (Coordinadora de Empresas de Transporte Urbano), entrevista en Exitosa. https://www.youtube.com/watch?v=E5_o4FhE3AA
- Martín Ojeda (gerente general del gremio de transporte interprovincial), entrevista. https://www.youtube.com/watch?v=Ahr0m3FadFI
- Reportaje sobre tres empresas amenazadas (Los Loritos, Cesosa y Corazón de Jesús). https://www.youtube.com/watch?v=z5XzsJ5Sk5Q
- Choferes de Tuchiza en una protesta (Latina). https://www.youtube.com/watch?v=n1Blxx__QcM
- Infobae, testimonios de choferes que paralizaron Lima. https://www.infobae.com/peru/2025/10/07/queremos-vivir-no-sobrevivir-con-miedo-los-desgarradores-testimonios-de-los-choferes-que-paralizaron-lima/
- UGREEN, tratamiento de datos del Centro de Monitoreo (reconocimiento local de rostros y placas). https://ai.ugreen.com/pages/data-processing-instructions-for-monitoring-center-functions
- Starter Kit oficial (según las reglas): https://ai.ugreen.com/pages/hackathon-starter-kit
- Sitio del hackathon: ugreenhackathon.devpost.com

Los videos de YouTube no se pudieron abrir durante el trabajo; lo citado de ellos viene de transcripciones pegadas por el autor.
