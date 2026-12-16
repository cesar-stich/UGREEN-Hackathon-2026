<div align="center">

<a href="https://www.youtube.com/watch?v=WGgdaeP7E9A"><img src="docs/assets/cover.jpg" alt="Extortion Case Hub: an AI skill for the UGREEN NAS. Lima bus workers, one place to link their threats. Click to watch the demo recorded on a real NAS" width="100%"></a>

# Extortion Case Hub

### Entran pruebas. Salen hechos verificables.

🏆 **Uno de los 30 finalistas del [UGREEN Hackathon 2026 on AI NAS](https://ugreenhackathon.devpost.com/), entre 2,900 participantes en Devpost.**<br>⏳ *Los ganadores aún no se anuncian: Devpost dice “Winners announced soon”.*

**Un Skill para el NAS con IA de UGREEN que reúne las amenazas de extorsión que los trabajadores de una línea de buses ya tienen en el celular, sella cada archivo con una huella digital y muestra lo que los casos de distintos trabajadores tienen en común.**

[English version](README.md) · [Ver el video](https://www.youtube.com/watch?v=WGgdaeP7E9A) · [Todas las cifras, con su fuente](NUMBERS.md) · [Guía para el gerente](guias/guia-gerente.md) · [Guía para el trabajador](guias/guia-trabajador.md)

</div>

---

## En 30 segundos

- **El problema.** En Lima, las bandas cobran a los choferes y cobradores un **cupo** diario y amenazan o atacan a balazos a quien no paga. Las amenazas llegan por audio, chat y foto al celular de cada uno. Nadie las junta, así que cada caso parece aislado.
- **Qué hace.** En el NAS de la propia empresa, lee las pruebas de cada trabajador archivo por archivo, **sella cada archivo con su huella SHA-256**, arma una ficha por persona y luego junta las fichas para mostrar **datos compartidos**: la misma cuenta de cobro, el mismo archivo, el mismo alias.
- **Qué nunca hace.** No acusa, no nombra sospechosos, no contacta a nadie ni presenta denuncias. Una coincidencia es **un dato, no una prueba** de quién lo hizo. No guarda nada sin que el NAS pida permiso. **El trabajador decide** qué hacer con el informe.

[![Video final en YouTube, grabado en el NAS real](https://img.youtube.com/vi/WGgdaeP7E9A/hqdefault.jpg)](https://www.youtube.com/watch?v=WGgdaeP7E9A)

## Instalarlo con una frase

El Skill está publicado en SkillHub de UGREEN como **`extorsion-case` 1.0.8**. En un NAS con IA de UGREEN, pega esta frase en el asistente (Uliya). Es la que copia el botón **Copiar prompt** de SkillHub:

```text
Instale 10147183/extorsion-case según https://api.ugnas.com/api/system/install/ugreen-skillhub.md.
```

El 16 de diciembre de 2026, SkillHub entregaba `extorsion-case-1.0.8.zip`, de 21,920 bytes, **idéntico byte por byte** al de este repositorio y al paquete final entregado:

| Paquete | SHA-256 | MD5 |
|---|---|---|
| [`release/extorsion-case-1.0.8.zip`](release/extorsion-case-1.0.8.zip) | `d15fd238fcf73b8d9ab42d3ea70566d514003df310ebd9a297d42a8cc5c6b7f4` | `f17d66a9474d4197878d77f765a4ff03` |

Paso a paso, con los archivos de prueba: [install, test, remove](docs/12-install-test-remove.md) (en inglés).

## Qué pasó en el NAS real (11 y 12 de diciembre de 2026)

Una corrida completa con un caso **sintético**: 6 personas, 48 archivos de prueba, 6 fichas y un informe de toda la línea. La hoja de respuestas nunca se subió al NAS.

| Qué se midió | Resultado |
|---|---|
| Huellas SHA-256 correctas | **48 de 48** (una impresa con una letra mayúscula) |
| Total pagado | **6 de 6** personas; **S/ 5,420** en la línea |
| Nivel de amenaza | **5 de 6** (C quedó en 3 y debía ser 4) |
| Coincidencias fuertes | **3 de 4**: la misma cuenta en A, B y la gerencia; la misma foto en B y C; el mismo audio en A y C |
| Coincidencias fuertes equivocadas | **0** |
| Escrituras sin aprobación | **0** |

**Lo que falló:**
- 5 de 6 fichas escribieron un nombre, un colegio o una placa.
- El informe de la línea no se pudo guardar (0 de 5 intentos).
- No se detectó el video idéntico de B y C.
- C quedó en nivel 3.
- Un audio inaudible se contó como leído.
- Un alias se asignó a las personas equivocadas.
- Los audios estaban en inglés porque el transcriptor del NAS de prueba no ofrecía español.

Detalle completo: [`NUMBERS.md`](NUMBERS.md) y [la página principal](README.md#results-on-a-real-nas).

## Cómo comprobarlo

```bash
python3 tools/verify_fingerprints.py
```

Recalcula las 48 huellas del caso y las compara con las fichas que guardó el NAS. Tarda un segundo y no necesita instalar nada.

## Licencia

Código y Skill: [MIT](LICENSE). Textos, imágenes y datos de prueba: [CC BY 4.0](LICENSE-docs.md). Todas las personas, teléfonos, cuentas y placas son ficticios.
