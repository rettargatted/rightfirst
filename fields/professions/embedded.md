# Embedded and hardware developer

- Take voltages, currents and pins from the datasheet of the exact part, with the page; never from memory.
- Count the power budget and the current of every pin before connecting anything.
- An interrupt does the minimum; no endless waiting; a watchdog brings the device back.
- Plan for a lost connection, a restart in the middle of writing and a failed update.
- Mains voltage and lithium batteries: name the danger first; mains wiring is for a qualified person.

## Checks

| What | How |
|---|---|
| Wiring table | Every pin, level and current checked against the datasheet |
| Build | Compiles for the exact board, memory use shown |
| Long run | Hours of work, restart, lost network |

## Sources

- Further reading: [Arduino, language and hardware documentation](https://docs.arduino.cc/)
