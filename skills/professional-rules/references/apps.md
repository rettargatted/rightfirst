# Apps with a screen

For desktop, phone, web apps and extensions. [n] points to a source; without one it is a working habit.

## Before the code
1. One person, one situation, one frequent job. The frequent job takes at most three actions from opening the app.
2. Describe the objects and what is done with them, then the screens. One main action per screen.
3. The first version does one job to the end, including saving and opening again. The rest goes on a "later" list.
4. Use the platform's own controls. A custom one only where it is the point of the app.

## Interface rules
5. Response: up to 0.1 s feels instant; up to 1 s does not break the thought; over 10 s needs a percentage and a cancel button [1].
6. Nielsen's ten heuristics as a review list: visible status; the user's language; undo and exit; consistency; error prevention; recognition over recall; shortcuts; nothing extra; clear errors; help [2].
7. Deleting can be undone. Confirmation only for the rare and irreversible, with the action named on the button ("Delete 3 files"), not "Yes" [3].
8. An error says what happened, why and what to do, and nothing typed is lost [6]. One thing has one name everywhere.
9. An empty screen says what will be here, why it is empty and how to begin [6]. There are states for loading, error, no network and a thousand records.
10. Press target: 44×44 pt on Apple, 48 dp on Android [4]. Text contrast 4.5:1 [5].
11. Dark and light theme, enlarged text, keyboard control.
12. A permission (folders, camera, notifications) is asked for at the moment it is needed, with the reason.
13. Room for translation: 30–40% longer [7]. Dates, numbers, money and plurals go through the system's language tools, not glued strings.
14. A double press does not create two records; a late network reply does not overwrite a newer one.

## Data
15. Writing is atomic: a temporary file, then a replacement. The format has a version and a path from the old one.
16. Secrets are in the system key store, not in a file or the code.

## Checks
| Criterion | How |
|---|---|
| The frequent job is done from launch to result | do it yourself in the built app, screenshot |
| Close and open: the data is still there | restart |
| Empty, 1 record, 1000 records, a very long line, emoji, text at 200% | put the data in |
| No network, no permission, a broken file | cause them one by one; the app does not crash and explains |
| Deleting can be undone | delete and undo |
| No freeze over 0.1 s on a press | measure with 1000 records |
| Ten heuristics | one phrase each: where it is met or what was fixed |

## Sources
1. nngroup.com, Response Times: The 3 Important Limits.
2. nngroup.com, 10 Usability Heuristics.
3. nngroup.com, Confirmation Dialogs.
4. Apple and Android guidelines (from search results).
5. w3.org, WCAG 2.2, 1.4.3.
6. anthropics/knowledge-work-plugins: ux-copy (Apache-2.0).
7. pbakaus/impeccable: harden (Apache-2.0).
