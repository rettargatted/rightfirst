<p align="center"><img src="../../assets/cover-en.png" alt="taskoutfit" width="100%"></p>

<h1 align="center">taskoutfit</h1>

<p align="center"><b>{tagline}</b></p>

{languages}

<p align="center"><sub>{note} <a href="../../README.md">English</a></sub></p>

## {install}

**Claude Code.** {install_claude}

```bash
claude plugin install taskoutfit --marketplace rettargatted/taskoutfit
```

**{install_others}**

| {program} | {install} |
|---|---|
| GitHub Copilot CLI | `copilot plugin marketplace add rettargatted/taskoutfit`<br>`copilot plugin install taskoutfit@taskoutfit` |
| VS Code | Command Palette, **Chat: Install Plugin from Source**, `https://github.com/rettargatted/taskoutfit` |
| Codex | `codex plugin marketplace add rettargatted/taskoutfit`<br>`/plugins`, `/hooks` |
| Gemini CLI | `gemini extensions install https://github.com/rettargatted/taskoutfit --ref gemini` |
| Factory Droid | `droid plugin marketplace add https://github.com/rettargatted/taskoutfit`<br>`droid plugin install taskoutfit@taskoutfit --scope user` |
| OpenCode | `opencode plugin add 'github:rettargatted/taskoutfit::path:plugin'` |
| Cursor, Qwen Code, Google Antigravity | [{see_list}](../PLUGINS.md#installation) |

{requirement}

## {diff}

| {request} | {without} | {with} |
|---|---|---|
| {d1a} | {d1b} | {d1c} |
| {d2a} | {d2b} | {d2c} |
| {d3a} | {d3b} | {d3c} |
| {d4a} | {d4b} | {d4c} |

## {how}

<p align="center"><img src="../../assets/demo-en.gif" alt="{how}" width="100%"></p>

{how_text}

<p align="center"><img src="../../assets/levels-en.png" alt="{how_levels}" width="100%"></p>

{how_enforced} [HOW-IT-WORKS](../HOW-IT-WORKS.md)

## {prof}

{prof_text}

<p align="center"><a href="../PROFESSIONS.md"><img src="../../assets/professions-en.png" alt="{prof}" width="100%"></a></p>

{prof_note}

## {parts}

| {part} | {function} |
|---|---|
| **checks** | {p_checks} |
| **briefs** | {p_briefs} |
| **professional rules** | {p_rules} |
| **corrections** | {p_corrections} |
| **working rules** | {p_working} |
| **planner** | {p_planner} |
| **prompt writer** | {p_prompts} |
| **strict check** | {p_strict} |
| **tool offers** | {p_tools} |
| **my skills** | {p_skills} |
| **model choice** | {p_model} |
| **command guard** | {p_guard} |
| **short output** | {p_output} |
| **continuation** | {p_continue} |
| **backups** | {p_backups} |

{commands_note}

| {message} | {effect} |
|---|---|
| `taskoutfit off briefs` / `taskoutfit on briefs` | {c_part} |
| `taskoutfit off` / `taskoutfit off everywhere` | {c_off} |
| `taskoutfit 1: …` | {c_level} |
| `remember: …` | {c_remember} |
| `continue the last chat` | {c_continue} |
| `taskoutfit usage` | {c_usage} |
| `taskoutfit status` | {c_status} |

## {existing}

{existing_text}

{moving_text} [SWITCHING](../SWITCHING.md)

## {compat}

| {program} | {status} | {who_model} |
|---|---|---|
| Claude Code | **{checked}** | {m_claude} |
| Gemini CLI | **{checked}** | {m_gemini} |
| OpenCode | **{checked}** | {m_opencode} |
| GitHub Copilot CLI, Codex | **{checked}** | {m_you} |
| VS Code, Cursor, Qwen Code, Google Antigravity, Factory Droid | {experimental} | {m_you} |

{legend}

## {security}

- {s1}
- {s2}
- {s3}

[SECURITY](../../SECURITY.md)

## {cost}

{cost_text} [MEASUREMENTS](../MEASUREMENTS.md#cost-since-080)

## {update}

| | Claude Code | {other} |
|---|---|---|
| {u_update} | `claude plugin update taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |
| {u_remove} | `remove taskoutfit completely`, `claude plugin uninstall taskoutfit@taskoutfit` | [PLUGINS](../PLUGINS.md) |

<sub>{footer} [MIT](../../LICENSE)</sub>
