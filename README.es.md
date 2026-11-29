[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Português (Brasil)](README.pt-BR.md)

# @@@

**Retoma donde lo dejaste.**

Una pequeña skill multilingüe de **Uppercut Studio** para volver a una tarea interrumpida. Escribe `@@@` para recuperar el contexto disponible y dar un siguiente paso útil.

[Descargar la última versión](https://github.com/Uppercut-Studio/aaa/releases/latest) · [Instalación con capturas (inglés)](docs/INSTALL.md) · [Novedades (inglés)](CHANGELOG.md)

## Empieza en tres pasos

1. Descarga el archivo correspondiente a tu aplicación.
2. Instala y activa **@@@** en tu asistente.
3. En una conversación que contenga el contexto de tu tarea, envía `@@@` o `@@@ continúa esta tarea`.

Recibirás una orientación breve, normalmente ninguna pregunta o una sola, y un siguiente paso concreto. Cambiar el idioma de esta página solo cambia la guía. El asistente sigue el idioma de tu petición; puedes pedir otro cuando quieras.

## Elige tu aplicación

VERSION representa el número de la versión publicada. Todos los paquetes comparten las mismas instrucciones.

| Aplicación | Instalación |
| --- | --- |
| Claude | Importa `aaa-skill-VERSION.zip` en **Plugins > Add > Upload plugin**, o en la opción de carga de Skills de tu cuenta |
| ChatGPT / Work | Si está disponible, usa **Plugins > Skills > Add > Upload from your computer** con el ZIP de la skill |
| GPT personalizado | Pega todo `aaa-instructions-VERSION.txt` en **Instructions** y ponle el nombre **@@@** |
| Codex terminal / IDE | Extrae la carpeta en `.agents/skills/aaa/`; invoca `$aaa` para comprobar que se detecta |
| Gemini app | Importa `aaa-universal-VERSION.zip` en **Customize > Skills > Create > Upload**, o carga su archivo `SKILL.md` |
| Gemini CLI | Extrae el ZIP y ejecuta `gemini skills install ./aaa --scope user` desde la carpeta que contiene `aaa` |
| Otros asistentes | Pega las instrucciones TXT en un campo de instrucciones compatible o en la conversación actual |

Si tu cuenta de Gemini aún permite editar Gems, pega el TXT en las instrucciones de un Gem. Sin instalación de skills, el texto pegado solo se aplica mientras ese contexto esté disponible. [Guía completa con capturas (inglés)](docs/INSTALL.md).

**El nombre es @@@.** El repositorio, los archivos y el identificador técnico usan `aaa`, porque esos campos no admiten `@@@`. Si vienes de la versión 1.x, sigue la [guía breve de migración (inglés)](docs/MIGRATING.md).

## Qué hace

- Recupera el contexto disponible sin repetir decisiones confirmadas.
- Hace una pregunta cada vez, con un máximo de tres por ronda; las interrupciones y los cambios de idioma no reinician el contador.
- Usa controles de preguntas cuando existen y texto breve cuando no.
- Explica los términos desconocidos dentro de la primera pregunta que requiere entenderlos.
- Puede comprobar un concepto ya explicado mediante una decisión útil del proyecto, sin imponer un examen.
- Busca permitir avanzar con unos 30 segundos de lectura y respuesta; no garantiza el tiempo de procesamiento.
- Deja un punto breve de retorno al pausar.

## Idiomas y activación

La guía está en inglés, chino simplificado, hindi, español y árabe estándar; también se conserva el portugués. Las cinco principales se eligieron por hablantes totales, contando segundas lenguas. [Criterio y fuente (inglés)](docs/LANGUAGES.md).

La skill puede responder en otros idiomas que admita el modelo. Preguntas, explicaciones y puntos de retorno siguen tu idioma; una entrega puede usar otro idioma solicitado. La calidad depende del modelo y no se han probado todos los idiomas.

`@@@` necesita instrucciones cargadas o detectables. Si los símbolos abren el selector de la aplicación, elige allí la skill. El [bloque opcional para el comando corto (inglés)](docs/SHORTCUT.md) ayuda a detectarla. Instalarla en una aplicación no la instala en otras.

## Actualizaciones

Para avisos opcionales, selecciona **Watch > Custom > Releases** en GitHub. Descarga la nueva versión y usa la opción de actualizar o sustituir de tu aplicación. En un GPT personalizado o Gem antiguo, reemplaza el texto de instrucciones. Las importaciones manuales no se actualizan solas. Guarda tus modificaciones por separado; las versiones anteriores siguen disponibles.

## Privacidad y publicación

Solo instrucciones: sin servidor, telemetría ni clave API adicional. Siguen vigentes los permisos, la suscripción y los costes de la aplicación. No promete memoria permanente ni ejecución después de cerrar la sesión.

Este es el repositorio público de Uppercut Studio bajo [licencia MIT](LICENSE), nacido del comando personal `@@@` de Rodrigo da Costa. El envío al directorio de OpenAI sigue pendiente de verificar al publicador. La publicación aquí no implica aprobación de OpenAI, Anthropic o Google.

[Privacidad (inglés)](PRIVACY.md) · [Límites de validación (inglés)](REVIEW.md) · [Mantenimiento (inglés)](docs/MAINTAINING.md) · Contacto: rodrigo@uppercut.studio
