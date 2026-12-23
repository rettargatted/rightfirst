<!-- Made by scripts/build.py from packaging/i18n/es.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>Una capa de calidad para asistentes de IA. Define la tarea, aplica las reglas de la profesión correspondiente y verifica el resultado antes de darlo por terminado.</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <a href="../../docs/i18n/uk.md">Українська</a> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <b>Español</b> · <a href="../../docs/i18n/pt.md">Português (Brasil)</a> · <a href="../../docs/i18n/fr.md">Français</a> · <a href="../../docs/i18n/de.md">Deutsch</a> · <a href="../../docs/i18n/ja.md">日本語</a> · <a href="../../docs/i18n/ko.md">한국어</a> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>Traducción de lo esencial. La versión completa y más reciente: <a href="../../README.md">English</a></sub></p>

## Instalación

**Un solo mensaje para su IA.** Copie este texto y envíelo al programa de IA que utiliza. Este identifica en qué programa funciona, instala el complemento y lo configura. El programa puede pedirle que apruebe sus comandos.

```text
Instala y configura taskoutfit para mí: https://github.com/rettargatted/taskoutfit
Lee https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md y sigue la parte correspondiente al programa en el que funcionas.
Realiza tú todos los pasos, elige los ajustes recomendados y comprueba el resultado. Recurre a mí solo para lo que no puedas hacer sin mí.
Deja como están mis ajustes, mis archivos y los demás complementos.
Si no tienes acceso a mi ordenador, no se puede instalar nada. Dilo en una frase, nombra Claude Code, Codex y Gemini CLI como programas donde este mensaje lo instala todo y, a partir de ahora, sigue en este chat las reglas de esa página.
Si la página tampoco se abre, sigue a partir de ahora en este chat estas reglas: valora la petición por su objetivo, comprueba los datos, calcula las cifras, compara el resultado con la petición e indica lo que no se ha comprobado.
```

Un chat en un sitio web no puede instalar programas. Allí, el mismo texto aplica las reglas al chat actual.

## Instalación manual

Para instalarlo por su cuenta, abra la sección que le convenga. Después, abra un chat nuevo.

<details>
<summary><b>Claude Code</b></summary>

Ejecute el comando en una terminal y abra un chat nuevo. Con el primer mensaje comienza una breve configuración.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

Ejecute en un terminal:

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>VS Code</b></summary>

Abra la paleta de comandos, elija **Chat: Install Plugin from Source** e introduzca esta dirección:

```
https://github.com/rettargatted/taskoutfit
```

</details>

<details>
<summary><b>Codex</b></summary>

Ejecute en un terminal; después escriba `/hooks` en Codex y apruebe los hooks de taskoutfit:

```bash
codex plugin marketplace add rettargatted/taskoutfit
codex plugin add taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

Ejecute en un terminal y confirme la instalación cuando el programa lo pregunte:

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

</details>

<details>
<summary><b>Cursor</b></summary>

Ejecute en un terminal y reinicie Cursor:

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

</details>

<details>
<summary><b>OpenCode</b></summary>

Ejecute en un terminal:

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

</details>

<details>
<summary><b>Qwen Code</b></summary>

Ejecute en un terminal y confirme la instalación cuando el programa lo pregunte:

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

</details>

<details>
<summary><b>Factory Droid</b></summary>

Ejecute en un terminal:

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

</details>

<details>
<summary><b>Google Antigravity</b></summary>

Ejecute en un terminal y confirme la instalación cuando el programa lo pregunte:

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

</details>

<details>
<summary><b>Varios programas a la vez, solo como texto</b></summary>

El instalador añade las reglas y habilidades a los programas que encuentra, sin código que se ejecute por sí solo. Muestra todos los cambios previstos y continúa solo tras su confirmación.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/install.py
```

</details>

<details>
<summary><b>Chats en sitios web: ChatGPT, Gemini, Claude</b></summary>

Los comandos crean la carpeta `taskoutfit-for-chats` con reglas concisas para los ajustes del chat y habilidades para subir donde el servicio lo admita.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/scripts/setup.py chat ~
```

</details>

Alcance y estado de cada complemento: [PLUGINS](../PLUGINS.md)

Requisito: Python 3.9 o posterior. Sin otras dependencias.

## La diferencia en la práctica

| Solicitud | Resultado frecuente sin reglas | Con taskoutfit |
|---|---|---|
| «Haz una página para nuestra cafetería» | Se crea una página de inmediato, con precios inventados y sin comprobarla en un teléfono | Primero se definen el público, el contenido y los criterios de aceptación. La página se revisa en ancho de teléfono y de ordenador, y se indican los datos que faltan |
| «Sigue sin funcionar» | Se prueba otra suposición | Se reproduce el fallo, se determina y corrige la causa y se repite el caso original |
| «Precios en euros, ya lo dije» | La indicación se pierde en el chat siguiente | La indicación se guarda y se aplica en los chats posteriores |
| «¿Qué diferencia hay entre TCP y UDP?» | Una respuesta | Una respuesta, sin pasos adicionales |

## Cómo funciona

<p align="center"><img src="../../assets/demo-en.gif" alt="Cómo funciona" width="100%"></p>

Cada solicitud recibe uno de cinco niveles, según la cantidad de trabajo y el coste de un error. La selección es automática y no requiere comandos. Una pregunta no recibe pasos adicionales; una tarea importante recibe reglas profesionales y una comprobación independiente; un proyecto crítico recibe una especificación, agentes distintos para el trabajo, la revisión y las pruebas, y un consejo de tres.

<p align="center"><img src="../../assets/levels-en.png" alt="Cinco niveles, de una pregunta a un proyecto crítico" width="100%"></p>

En Claude Code, el programa devuelve el trabajo mientras falte una comprobación obligatoria. El número de devoluciones es limitado y las comprobaciones no realizadas se indican en la respuesta. [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## Profesiones y tareas

Reglas para 142 profesiones y tareas, 426 métodos de trabajo y 13 normas detalladas. Las reglas aplicables se seleccionan para cada solicitud y solo se cargan esas; las demás no ocupan espacio en el chat.

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="Profesiones y tareas" width="100%"></a></p>

Las fichas de salud, derecho, finanzas y construcción contienen reglas generales de trabajo. No sustituyen a un profesional autorizado.

## Componentes

| Componente | Función |
|---|---|
| **checks** | Determina la profundidad de la verificación de cada solicitud |
| **briefs** | Convierte una solicitud breve en una especificación |
| **professional rules** | Aplica las normas de la profesión correspondiente |
| **corrections** | Guarda las correcciones del usuario y las aplica después |
| **working rules** | Exige verificar en lugar de suponer y no hacer cambios ajenos a la solicitud |
| **planner** | Gestiona proyectos grandes a lo largo de varios chats |
| **prompt writer** | Prepara instrucciones para otras herramientas de IA: imágenes, vídeo, voz y código |
| **strict check** | Revisión ampliada para salud, dinero, derecho y eliminación irreversible |
| **tool offers** | Recomienda una herramienta de una lista revisada. La instalación requiere aprobación |
| **my skills** | Tiene en cuenta las habilidades ya instaladas |
| **model choice** | En Claude Code asigna a cada solicitud un modelo adecuado, nunca superior al elegido para el chat |
| **command guard** | Retiene un comando que destruiría trabajo hasta que usted acepte |
| **short output** | Acorta las salidas largas de pruebas y compilaciones. Los errores se conservan enteros y el texto completo se guarda en un archivo |
| **continuation** | Anota dónde se detuvo un chat para que el siguiente en la misma carpeta pueda continuar |
| **backups** | Crea cada semana una copia local de la configuración de Claude |

Escriba sus solicitudes en español; las respuestas también serán en español. Los comandos son iguales en todos los idiomas:

| Mensaje | Efecto |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | Desactiva o activa un componente |
| `taskoutfit off` / `taskoutfit off everywhere` | Suspende taskoutfit en este chat o en todos |
| `taskoutfit 1: …` | Fija el nivel manualmente, de 0 a 4 |
| `remember: …` | Guarda una regla para todos los chats posteriores |
| `continue the last chat` | Continúa donde se detuvo el chat anterior de esta carpeta |
| `taskoutfit usage` | Muestra el uso de los últimos días por modelo y proyecto |
| `taskoutfit status` | Ejecuta una autocomprobación, sin llamadas al modelo |

## Configuración existente

taskoutfit funciona con la configuración que ya existe. A petición, revisa CLAUDE.md, las reglas y las habilidades y propone mejoras. Cada cambio se muestra completo y se realiza solo tras su aprobación; las versiones anteriores se conservan y pueden restaurarse.

Si viene de otro proyecto, una tabla de doce proyectos conocidos muestra qué sustituye a qué. [SWITCHING](../SWITCHING.md)

## Compatibilidad

| Programa | Estado | Modelo |
|---|---|---|
| Claude Code | **comprobado** | taskoutfit lo elige para cada solicitud |
| Gemini CLI | **comprobado** | taskoutfit pasa las preguntas sencillas de Pro a Flash (experimental) |
| OpenCode | **comprobado** | taskoutfit pasa las preguntas sencillas a un modelo más barato del mismo proveedor (experimental) |
| GitHub Copilot CLI, Codex | **comprobado** | el modelo que usted eligió |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | experimental | el modelo que usted eligió |

*Comprobado*: instalado y con la carga confirmada por el programa. *Experimental*: creado según la documentación oficial del programa y aún no confirmado en él. Si un programa no permite que un plugin cambie el modelo, solo falta esta función.

## Seguridad y privacidad

- Sin servidor, cuenta, telemetría ni servicios en segundo plano
- No se piden contraseñas ni claves
- Todos los datos se guardan localmente y pueden eliminarse por completo

[SECURITY](../../SECURITY.md)

## ¿Cuánto cuesta?

taskoutfit es gratuito. En un chat de Claude Code con Opus, una solicitud corriente consumió entre un 45 y un 61 % menos que sin taskoutfit, porque responde Sonnet; una importante consumió entre un 10 y un 14 % más, porque después se hace una comprobación. En un chat con Sonnet, una pregunta sencilla consumió entre un 82 y un 88 % menos, porque responde Haiku; las demás solicitudes no resultan más baratas allí. [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## Actualización y eliminación

| | Claude Code | Otros programas |
|---|---|---|
| Actualizar | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| Eliminar | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>Proyecto independiente, sin relación con Anthropic ni con los fabricantes de los demás programas. [MIT](../../LICENSE)</sub>
