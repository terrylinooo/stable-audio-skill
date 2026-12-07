# stable-audio-skill

[English](../README.md) · [繁體中文](README.zh-TW.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Español** · [Português](README.pt-BR.md) · [Italiano](README.it.md) · [Русский](README.ru.md) · [Türkçe](README.tr.md) · [العربية](README.ar.md) · [Tiếng Việt](README.vi.md) · [Bahasa Indonesia](README.id.md)

![stable-audio-skill](../assets/cover.webp)

Crea efectos de sonido y música de fondo para tus juegos en tu propio equipo con solo pedírselo a tu asistente de programación. Esta skill para **Claude Code** y **OpenAI Codex** ejecuta en local los modelos de pesos abiertos **Stable Audio 3** de Stability AI. Se encarga de instalarlos, redactar el prompt, generar varias versiones y preparar los archivos de audio.

> Herramienta no oficial. Stability AI no la ha creado ni avalado, ni está vinculada a ella. La skill no incluye los pesos de los modelos. Debes descargarlos por tu cuenta y aceptar la licencia de Stability AI.

## Muestras hechas con este skill

Generadas al probar este skill, tal cual las guardó (activa el sonido).

**Claude Code** · `/stable-audio music relaxed lo-fi exploration music, 15 seconds` · GPU Intel

https://github.com/user-attachments/assets/8e461b8e-b74e-4d3d-82ff-05ced0b34ee6

**Codex** · `$stable-audio sfx metal treasure chest opening` · GPU Intel

https://github.com/user-attachments/assets/caba3c19-3e8c-4083-a413-00f91a60fed3

**Codex** · `$stable-audio sfx heavy wooden door slammed shut` · CPU

https://github.com/user-attachments/assets/543883de-b236-44f3-811b-64f22fe70c20

**`/stable-audio music`** · música de jefe final, 30 s · GPU Intel

https://github.com/user-attachments/assets/271f4e27-0337-4b54-b98e-449e26f501e3

## Pruebas y muestras de audio

¿Quieres oír cómo suena antes de instalar la skill? Ambos artículos incluyen los resultados de las pruebas y muestras de audio que puedes reproducir directamente en la página.

- Efectos de sonido — [Stable Audio 3 Small SFX a prueba](https://terryl.in/es/blog/stable-audio-3-small-sfx)
- Música, voces y letras, aceleración con GPU Intel — [Generación de música con Stable Audio 3 a prueba](https://terryl.in/es/blog/stable-audio-3-music)

## Qué hace

- Genera efectos de sonido con Small SFX y música con Small o con Medium, si quieres pistas más largas y elaboradas.
- Describe el sonido en el idioma que quieras. El asistente redacta el prompt en inglés y te lo muestra.
- Cada solicitud genera 3 versiones por defecto. La semilla de cada una queda guardada para que puedas volver a generarla.
- En los efectos de sonido recorta los silencios y aplica un fundido de salida breve. En la música ajusta la sonoridad a -16 LUFS. Exporta en WAV y MP3 (también en OGG si lo pides) y conserva la salida original del modelo.
- Cada carpeta de salida tiene un pequeño archivo `index.html` para escuchar y comparar todas las versiones.
- Antes de hacer cambios, la instalación te muestra qué se descargará, cuánto ocupa y dónde se guardará, y te pide confirmación. La generación funciona sin conexión.

## Instalación

En Claude Code
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.claude/skills/stable-audio
```

En Codex
```
git clone https://github.com/terrylinooo/stable-audio-skill ~/.agents/skills/stable-audio
```

También puedes pedírselo directamente al asistente.
```
Instala esta skill: https://github.com/terrylinooo/stable-audio-skill
```

Para usar la skill en un solo proyecto, clona el repositorio en `.claude/skills/stable-audio` (Claude Code) o `.agents/skills/stable-audio` (Codex) dentro del proyecto. Si la skill no aparece, reinicia el asistente.

Necesitas Linux x86-64 o un Mac con Apple Silicon (en Windows, mediante WSL2), Python 3.9 o posterior, `git`, [`uv`](https://docs.astral.sh/uv/) y `ffmpeg` para MP3, OGG y el posprocesado.

## Uso

La primera vez que uses la skill, comprobará tu sistema y te ofrecerá la instalación. Solo se instalará algo si das tu visto bueno.

En Claude Code
```
/stable-audio doctor
/stable-audio setup
/stable-audio sfx sonido de una puerta corredera futurista al abrirse
/stable-audio sfx pisada de una bota pesada sobre un suelo metálico, 5 versiones
/stable-audio music música tranquila para el menú principal, 60 segundos
/stable-audio music música épica para un combate contra un jefe, en OGG para Godot
```

En Codex (escribe `$` en lugar de `/` o selecciona la skill con `/skills`)
```
$stable-audio doctor
$stable-audio setup
$stable-audio sfx sonido de una puerta corredera futurista al abrirse
$stable-audio music música tranquila para el menú principal, 60 segundos
```

### O simplemente pídelo

No hace falta ningún comando. Describe el sonido con tus palabras y tanto Claude Code como Codex eligen el skill por su cuenta.
```
Hazme un efecto de disparo de pistola láser para mi juego
Necesito 60 segundos de música tranquila para el menú principal
Dame 5 versiones de un sonido de moneda, en ogg para Godot
```

| Subcomando | Qué hace |
|---|---|
| `doctor` | Comprueba el hardware, el disco, las herramientas y lo que ya está instalado, sin hacer cambios |
| `setup` | Muestra el plan de instalación e instala tras tu confirmación |
| `sfx` | Genera efectos de sonido (3 s y 3 versiones por defecto) |
| `music` | Genera música (30 s y 3 versiones por defecto, con Medium si lo pides) |

Los archivos se guardan en `./stable-audio-output/<time>-<name>/` dentro del proyecto.

## Hardware

| Backend | Estado | 30 s de música con Small |
|---|---|---|
| CPU (versión oficial de LiteRT) | Probado en Linux | ~20 s |
| GPU Intel (PyTorch XPU, fp16) | Experimental, probado en un portátil con Intel Core Ultra 5 | ~2 s |
| Mac con Apple Silicon (versión oficial de MLX) | Experimental, aún sin probar con esta skill | — |
| Windows (WSL2 + CPU) | Sin probar | — |
| NVIDIA | Aún sin soporte | — |

Los tiempos corresponden solo a la generación y se midieron en un único portátil. El backend para GPU Intel requiere descargas más grandes y permiso para acceder a los pesos restringidos de PyTorch en Hugging Face. Consulta [references/hardware.md](../references/hardware.md) (en inglés) para más detalles.

### Mac

En un Mac con Apple Silicon (M1 o posterior), `setup` selecciona el backend `mlx`, que ejecuta la versión oficial de MLX de Stability AI en la GPU del Mac. Instala primero `git` y `uv` (por ejemplo, con `brew install git uv ffmpeg`). El backend `mlx` aún no se ha probado con esta skill. Si falla, usa el backend de CPU:
```
/stable-audio setup --backend cpu
```
En los Mac con procesador Intel puedes probar el backend de CPU (sin probar).

### Windows

No se admite la ejecución nativa en Windows. Usa WSL2 (sin probar):
1. En PowerShell, ejecuta `wsl --install` y reinicia el equipo. Este comando instala Ubuntu.
2. En Ubuntu, instala las herramientas y tu agente (Claude Code o Codex):
```
sudo apt update && sudo apt install -y git ffmpeg python3
curl -LsSf https://astral.sh/uv/install.sh | sh
```
3. En Ubuntu, instala esta skill con el comando `git clone` para Linux que aparece más arriba, inicia el agente en Ubuntu y usa el backend de CPU.

### Usar una GPU de Intel en Codex

El entorno aislado de Codex impide el acceso a la GPU, así que el backend para GPU de Intel no funciona dentro de ese entorno con la configuración predeterminada. Puedes aprobar la ejecución del comando fuera del entorno aislado cuando Codex te lo pida o permitirla de forma permanente con una regla de Codex que solo se aplique a este script. Ejecuta este comando para mostrar la regla:
```
python3 ~/.agents/skills/stable-audio/scripts/stable_audio.py codex-rule
```
Guarda la salida en `~/.codex/rules/stable-audio.rules` y reinicia Codex. Este ajuste no hace falta en Claude Code.

## Limitaciones

- El modelo no puede cantar una letra que le des. Las voces suenan como texturas sonoras ininteligibles y las letras en chino no funcionan.
- El modelo no interpreta bien los prompts en otros idiomas. La documentación de los modelos usa prompts en inglés, así que el asistente los redacta en ese idioma.
- Small solo genera hasta 2 minutos de música. Medium llega a 6 min 20 s.
- No hay garantía de que los bucles suenen sin cortes. Comprueba el punto de unión antes de publicar el juego.

## Licencia

- Esta skill se distribuye con la licencia [MIT](../LICENSE).
- Los modelos Stable Audio 3 se rigen por la Stability AI Community License. Su uso es gratuito para investigación, fines no comerciales y fines comerciales si tus ingresos anuales, sumados a los de tus entidades afiliadas, son inferiores a 1 millón de dólares estadounidenses. Para uso comercial es obligatorio registrarse en <https://stability.ai/community-license>. Entre tú y Stability AI, los contenidos que generes te pertenecen en la medida en que lo permita la ley. Puedes consultar un resumen en [references/license.md](../references/license.md) (en inglés). Esto no constituye asesoramiento jurídico.

## Más artículos del autor

Artículos sobre herramientas de IA para el desarrollo de videojuegos, disponibles en 15 idiomas en <https://terryl.in/es/blog>.
