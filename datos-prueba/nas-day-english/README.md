# The exact build that was run on the real NAS (12 December 2026)

The original test case in [`../paquetes/`](../paquetes/) has **Spanish** voice notes, because the problem is Peruvian. The NAS that was assigned for testing has a speech-to-text model that lists Chinese, English, German and Japanese, **not Spanish**. So, without touching the Skill, the 18 voice notes of the case (and the one in the "new files" batch) were **regenerated in English** with the same content, date and speaker, and every voice note was saved as `.m4a`. Names of places and groups stay Spanish (*Los Malditos del Puente*, *los de la Curva*, *el Tío*, *Los Tiburones del Cono*, *Mercado*, *Puente*…). Screenshots, chats, the letter, the note and the minutes stay in Spanish; the NAS reads them with OCR, not speech-to-text.

| File | What it is |
|---|---|
| `Caso-Linea47.zip` | The evidence uploaded to the NAS: 6 person folders, an empty folder F and the route file |
| `Nuevos.zip` | The 3 "what is new" files (not used in the real-NAS run) |
| `Intercambio.zip` | The cross-company indicator file (not used in the real-NAS run) |
| `EXPECTED-RESULTS.md` | The quick test and expected results, in English, for this build |
| `RESPUESTAS-ESPERADAS.md` | The file-by-file answer key, in Spanish, for this build (**never uploaded to the NAS**) |
| `QA-AUDIO-INGLES.md` | A local control: the English audio understood by an independent speech-to-text model (not the NAS's) |

When you run the Skill on a copy of this build, say that the audio is in English: *"…The audio is in English. There are no cameras."*

The audio fingerprints differ from the Spanish builds (for example, the voice note that both A and C received is `b0ff0b11…` here); in every build it is byte-identical between A and C, which is what the match needs.
