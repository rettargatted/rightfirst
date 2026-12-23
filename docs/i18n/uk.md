<!-- Made by scripts/build.py from packaging/i18n/uk.txt: edit that file -->
<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>Рівень якості для ШІ-асистентів. Визначає завдання, застосовує правила відповідної професії та перевіряє результат, перш ніж повідомити про його готовність.</b></p>

<p align="center" id="languages">
<a href="../../README.md">English</a> · <b>Українська</b> · <a href="../../README.ru.md">Русский</a> · <a href="../../docs/i18n/zh.md">简体中文</a> · <a href="../../docs/i18n/es.md">Español</a> · <a href="../../docs/i18n/pt.md">Português (Brasil)</a> · <a href="../../docs/i18n/fr.md">Français</a> · <a href="../../docs/i18n/de.md">Deutsch</a> · <a href="../../docs/i18n/ja.md">日本語</a> · <a href="../../docs/i18n/ko.md">한국어</a> · <a href="../../docs/i18n/hi.md">हिन्दी</a> · <a href="../../docs/i18n/it.md">Italiano</a>
</p>

<p align="center"><sub>Переклад основного. Повна й найновіша версія: <a href="../../README.md">English</a></sub></p>

## Встановлення

**Одне повідомлення для Вашого ШІ.** Скопіюйте цей текст і надішліть його ШІ-програмі, якою Ви користуєтеся. Вона визначить, де працює, встановить плагін і налаштує його. Програма може запитати дозвіл на виконання команд.

```text
Встанови й налаштуй для мене taskoutfit: https://github.com/rettargatted/taskoutfit
Прочитай https://raw.githubusercontent.com/rettargatted/taskoutfit/main/INSTALL.md і виконай розділ для тієї програми, в якій ти працюєш.
Зроби всі кроки самостійно, вибери рекомендовані налаштування й перевір результат. Звертайся до мене лише по те, що без мене зробити неможливо.
Мої налаштування, файли та інші плагіни залиш без змін.
Якщо ти не маєш доступу до мого комп’ютера, встановити нічого не можна. Скажи про це одним реченням, назви Claude Code, Codex і Gemini CLI як програми, де це повідомлення встановить усе, і надалі дотримуйся в цьому чаті правил із цієї сторінки.
Якщо й сторінка не відкривається, надалі дотримуйся в цьому чаті таких правил: оцінюй запит за метою, перевіряй факти, обчислюй цифри, звіряй результат із запитом і називай те, що не перевірено.
```

Чат на сайті не може встановлювати програми. У ньому цей самий текст застосовує правила до поточного чату.

## Встановлення вручну

Для самостійного встановлення розгорніть відповідний розділ. Після встановлення відкрийте новий чат.

<details>
<summary><b>Claude Code</b></summary>

Виконайте команду в терміналі та відкрийте новий чат. Коротке налаштування почнеться з першого повідомлення.

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

</details>

<details>
<summary><b>GitHub Copilot CLI</b></summary>

Виконайте в терміналі:

```bash
copilot plugin marketplace add rettargatted/taskoutfit
copilot plugin install taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>VS Code</b></summary>

Відкрийте палітру команд, виберіть **Chat: Install Plugin from Source** і введіть адресу:

```
https://github.com/rettargatted/taskoutfit
```

</details>

<details>
<summary><b>Codex</b></summary>

Виконайте в терміналі, потім введіть у Codex `/hooks` і підтвердьте обробники taskoutfit:

```bash
codex plugin marketplace add rettargatted/taskoutfit
codex plugin add taskoutfit@taskoutfit
```

</details>

<details>
<summary><b>Gemini CLI</b></summary>

Виконайте в терміналі й підтвердьте встановлення, коли програма про це запитає:

```bash
gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini
```

</details>

<details>
<summary><b>Cursor</b></summary>

Виконайте в терміналі й перезапустіть Cursor:

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
mkdir -p ~/.cursor/plugins/local
cp -R ~/taskoutfit/plugin ~/.cursor/plugins/local/taskoutfit
```

</details>

<details>
<summary><b>OpenCode</b></summary>

Виконайте в терміналі:

```bash
opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'
```

</details>

<details>
<summary><b>Qwen Code</b></summary>

Виконайте в терміналі й підтвердьте встановлення, коли програма про це запитає:

```bash
git clone -b qwen https://github.com/rettargatted/taskoutfit ~/taskoutfit-qwen
qwen extensions install ~/taskoutfit-qwen
```

</details>

<details>
<summary><b>Factory Droid</b></summary>

Виконайте в терміналі:

```bash
droid plugin marketplace add https://github.com/rettargatted/taskoutfit
droid plugin install taskoutfit@taskoutfit --scope user
```

</details>

<details>
<summary><b>Google Antigravity</b></summary>

Виконайте в терміналі й підтвердьте встановлення, коли програма про це запитає:

```bash
git clone -b antigravity https://github.com/rettargatted/taskoutfit ~/taskoutfit-antigravity
agy plugin install ~/taskoutfit-antigravity
```

</details>

<details>
<summary><b>Кілька програм одночасно, лише текстом</b></summary>

Інсталятор додає правила й навички до знайдених програм, без коду, що працює самостійно. Він показує всі заплановані зміни й починає роботу лише після підтвердження.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/install.py
```

</details>

<details>
<summary><b>Чати на сайтах: ChatGPT, Gemini, Claude</b></summary>

Команди створюють папку `taskoutfit-for-chats` зі стислими правилами для налаштувань чату й навичками для завантаження, якщо сервіс їх підтримує.

```bash
git clone https://github.com/rettargatted/taskoutfit ~/taskoutfit
python3 ~/taskoutfit/scripts/setup.py chat ~
```

</details>

Можливості та статус кожного плагіна: [PLUGINS](../PLUGINS.md)

Потрібен Python 3.9 або новіший. Інших залежностей немає.

## Різниця на практиці

| Запит | Частий результат без правил | З taskoutfit |
|---|---|---|
| «Зроби сторінку для нашої кав'ярні» | Сторінка з'являється одразу, з вигаданими цінами й без перевірки на телефоні | Спершу визначаються аудиторія, зміст і критерії приймання. Сторінку переглянуто на ширині телефона й комп'ютера, відсутні відомості перелічено |
| «Досі не працює» | Перевіряється ще одне припущення | Помилку відтворено, причину встановлено й усунено, початковий сценарій повторено |
| «Ціни в євро, я вже казав» | Вказівка губиться в наступному чаті | Вказівку збережено, вона діє в наступних чатах |
| «Чим TCP відрізняється від UDP?» | Відповідь | Відповідь без додаткових етапів |

## Як це працює

<p align="center"><img src="../../assets/demo-en.gif" alt="Як це працює" width="100%"></p>

Кожен запит отримує один із п'яти рівнів залежно від обсягу роботи та ціни помилки. Вибір автоматичний, команди не потрібні. Запитання не отримує додаткових етапів; важливе завдання отримує професійні правила й незалежну перевірку; критичний проєкт отримує технічне завдання, окремих агентів для виконання, перевірки й тестування та раду з трьох учасників.

<p align="center"><img src="../../assets/levels-en.png" alt="П'ять рівнів: від запитання до критичного проєкту" width="100%"></p>

У Claude Code програма повертає роботу, доки не виконано обов'язкову перевірку. Кількість повернень обмежена, а невиконані перевірки названо у відповіді. [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## Професії та завдання

Правила для 142 професій і завдань, 426 методів роботи та 13 докладних стандартів. Правила добираються до кожного запиту, і завантажуються лише вони; решта не займає місця в чаті.

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="Професії та завдання" width="100%"></a></p>

Картки з медицини, права, фінансів і будівництва містять загальні правила роботи. Вони не замінюють ліцензованого фахівця.

## Компоненти

| Компонент | Призначення |
|---|---|
| **checks** | Визначає глибину перевірки для кожного запиту |
| **briefs** | Перетворює короткий запит на технічне завдання |
| **professional rules** | Застосовує стандарти відповідної професії |
| **corrections** | Зберігає виправлення користувача й застосовує їх надалі |
| **working rules** | Вимагає перевірки замість припущень і жодних змін поза запитом |
| **planner** | Веде великі проєкти впродовж кількох чатів |
| **prompt writer** | Готує запити для інших ШІ-інструментів: зображення, відео, голос, код |
| **strict check** | Розширена перевірка для здоров'я, грошей, права та безповоротного видалення |
| **tool offers** | Радить інструмент із перевіреного списку. Встановлення лише за згодою |
| **my skills** | Враховує вже встановлені навички |
| **model choice** | У Claude Code призначає кожному запиту відповідну модель, не вищу за вибрану для чату |
| **command guard** | Затримує команду, яка знищить роботу, доки Ви не погодитеся |
| **short output** | Скорочує довгий вивід тестів і збірок. Помилки залишаються повністю, повний текст зберігається у файлі |
| **continuation** | Записує, на чому зупинився чат, щоб наступний у тій самій теці міг продовжити |
| **backups** | Щотижня створює локальну копію налаштувань Claude |

Пишіть запити українською, відповіді теж будуть українською. Команди однакові для всіх мов:

| Повідомлення | Дія |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | Вимикає або вмикає один компонент |
| `taskoutfit off` / `taskoutfit off everywhere` | Призупиняє taskoutfit у цьому чаті або в усіх чатах |
| `taskoutfit 1: …` | Задає рівень вручну, від 0 до 4 |
| `remember: …` | Зберігає правило для всіх наступних чатів |
| `continue the last chat` | Продовжує з місця, де зупинився попередній чат у цій теці |
| `taskoutfit usage` | Показує використання за останні дні за моделями та проєктами |
| `taskoutfit status` | Самоперевірка без звернень до моделі |

## Наявні налаштування

taskoutfit працює разом із наявними налаштуваннями. На прохання він переглядає CLAUDE.md, правила й навички та пропонує поліпшення. Кожну зміну показано повністю, її вносять лише після згоди; попередні версії зберігаються, їх можна повернути.

Для переходу з іншого проєкту є таблиця дванадцяти відомих проєктів: що чим замінюється. [SWITCHING](../SWITCHING.md)

## Сумісність

| Програма | Стан | Модель |
|---|---|---|
| Claude Code | **перевірено** | taskoutfit вибирає її для кожного запиту |
| Gemini CLI | **перевірено** | taskoutfit переводить прості запитання з Pro на Flash (експериментально) |
| OpenCode | **перевірено** | taskoutfit переводить прості запитання на дешевшу модель того самого постачальника (експериментально) |
| GitHub Copilot CLI, Codex | **перевірено** | вибрана Вами модель |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | експериментально | вибрана Вами модель |

*Перевірено*: встановлено, і програма підтвердила завантаження. *Експериментально*: створено за офіційною документацією програми, у самій програмі ще не підтверджено. Якщо програма не дозволяє плагіну змінювати модель, відсутня лише ця функція.

## Безпека та приватність

- Без сервера, облікового запису, телеметрії та фонових служб
- Паролі й ключі не запитуються
- Усі дані зберігаються локально, їх можна повністю видалити

[SECURITY](../../SECURITY.md)

## Скільки це коштує?

taskoutfit безкоштовний. У чаті Claude Code на Opus звичайний запит витратив на 45–61% менше, ніж без taskoutfit, бо відповідає Sonnet; важливий витратив на 10–14% більше, бо виконується перевірка. У чаті на Sonnet просте запитання витратило на 82–88% менше, бо відповідає Haiku; інші запити там не дешевші. [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## Оновлення та видалення

| | Claude Code | Інші програми |
|---|---|---|
| Оновити | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| Видалити | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>Незалежний проєкт, не пов'язаний з Anthropic або розробниками інших програм. [MIT](../../LICENSE)</sub>
