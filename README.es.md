[English](README.md) · [中文](README.zh-CN.md) · [हिन्दी](README.hi.md) · [Español](README.es.md) · [العربية](README.ar.md) · [Português (Brasil)](README.pt-BR.md)

# @@@

**Una skill para la IA que ya usas. Configúrala una vez; después, escribe `@@@`.**

## Instala con una petición

Copia esto en tu chat con la IA:

```text
Instala la skill @@@ de https://github.com/Uppercut-Studio/aaa para que pueda escribir @@@ cuando quiera retomar mi trabajo. Sigue AI_START.md, conserva mis instrucciones actuales y comprueba dónde quedó guardada. Si no puedes instalarla aquí, dame el paso de configuración más sencillo disponible y dime qué falta hacer.
```

Una petición inicia la configuración; algunas apps aún requieren guardar o subir un archivo manualmente. La IA debe confirmar si instaló la skill completa, guardó la alternativa breve o solo la cargó en esta conversación.

[Configurar @@@](docs/INSTALL.md) · [Descargar la skill](https://github.com/Uppercut-Studio/aaa/releases/latest/download/aaa.zip) · [Sin importación de skills: guarda el comando corto](docs/SHORTCUT.md)

**¿Perdiste el hilo? Retómalo.**

@@@ es un pequeño conjunto de instrucciones para el asistente de IA que ya usas. Te ayuda a recordar dónde paraste, conservar tus decisiones y dar el siguiente paso.

**Sin elegir un modelo especial ni añadir una clave API.** Siguen vigentes los costes y límites de tu aplicación.

## Un ejemplo

*Con las instrucciones ya cargadas en una conversación sobre tu app:*

> **Tú:** @@@
>
> **IA:** La pantalla de acceso está lista. Falta comprobar que funciona. Abre la vista previa e intenta iniciar sesión una vez.

Si falta una decisión, hace una pregunta corta. Si puede realizar el siguiente paso con tu autorización actual, lo hace.

## Pruébalo en tu conversación

Pega esto en el chat de tu proyecto:

```text
Usa @@@ de https://github.com/Uppercut-Studio/aaa en esta conversación. Lee AI_START.md y las instrucciones de la skill, y ayúdame a retomar mi tarea actual.
```

Tu asistente necesita abrir enlaces. Si no puede, pega las [instrucciones](SKILL.md) en el chat. Esto permite probarlo en esa conversación; no lo instala para todos los chats futuros.

Una vez cargado, envía `@@@` cuando pierdas el hilo. Usa el contexto al que el asistente tenga acceso. En un chat nuevo, añade una frase sobre tu tarea.

[Instalar para después — guía en inglés](docs/INSTALL.md) · [Descargar](https://github.com/Uppercut-Studio/aaa/releases/latest)

## Menos lectura. Menos repetir.

- Un recordatorio breve y un siguiente paso útil.
- Normalmente ninguna pregunta o solo una. Máximo tres por ronda.
- Opciones para pulsar cuando la aplicación lo permita.
- Palabras nuevas explicadas cuando las necesitas.
- Tu idioma, sin empezar de nuevo al cambiarlo.

Puede ayudarte a aplicar algo que ya aprendiste en una decisión real del proyecto. Sin examen aparte.

## Dudas rápidas

**¿Qué modelo?** Empieza con el asistente que ya usas. @@@ aporta instrucciones, no un modelo propio. El resultado depende de la aplicación, el modelo y el contexto disponible.

**¿Necesita un modelo rápido?** No exige una velocidad concreta. “Unos 30 segundos” es un objetivo interno para reducir lo que tú necesitas leer o responder. No es un temporizador ni una promesa de velocidad de la IA.

**¿Siempre basta con escribir @@@?** Primero deben estar cargadas las instrucciones. Si `@` abre un selector, elige la skill allí. En Codex también puedes usar `$aaa` una vez instalada. [Ayuda con el comando](docs/SHORTCUT.md).

**¿Actualizaciones?** Elige **Watch → Custom → Releases** en GitHub para recibir avisos opcionales. Actualiza tu copia al salir una versión; las importaciones manuales no se actualizan solas.

---

Por **Uppercut Studio** · [MIT](LICENSE) · [Privacidad](PRIVACY.md)

Diseño inspirado en investigaciones; los beneficios de esta skill no se han medido en un estudio controlado con usuarios. [Investigación y límites](docs/SCIENCE.md) · [Revisión simulada del texto](docs/COPY_REVIEW.md).

El nombre es **@@@**; la dirección usa **aaa**. Este es el repositorio oficial del estudio, sin respaldo de los proveedores de IA. El envío al directorio de OpenAI sigue pendiente de verificar al publicador.

[Para asistentes de IA](AI_START.md) · [Cambios](CHANGELOG.md) · [Mantenimiento](docs/MAINTAINING.md)
