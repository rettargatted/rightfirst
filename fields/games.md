# Making games

[n] points to a source; without one it is a working habit. Installing, saves and tactics of other people's games do not belong here.

## Before the code
1. One phrase: what the player does again and again and why it is pleasant. The loop: action, the game's reply, reward, a new goal.
2. A prototype answers one question ("is dodging fun?"). The signs of "go on" and "drop it" are written down in advance [1].
3. In a prototype only the main action is done well; the rest is grey blocks [1].
4. The engine follows the task and what the person already has installed. A simple browser game needs no engine.

## Feel
5. First playable without effects, then the effects [2].
6. The reply to a press is visible in the next frame. Three steps of events: small, medium, large; the strength of the reply grows with them [2].
7. Frame freeze: a medium event 0.04–0.06 s, a large one 0.10–0.15 s. The camera shakes, not the body with physics [2]. Shaking and flashes can be reduced in the settings.
8. Movement is counted from time, not from the number of frames.

## Levels and difficulty [3]
9. Measure the real jump and speed. A required gap is about 0.7 of the limit, an optional one up to 0.95.
10. A new thing is learned where a mistake is cheap; then it is tested; then it is combined with the familiar.
11. No dead ends without a way out. After losing, the player understands why and starts again quickly.

## Saves [4]
12. Data is written, not engine objects; there is a version number and a path from old ones; a newer version is not opened, it explains itself.
13. Writing goes through a temporary file with a replacement, and the previous copy stays.

## Speed [5]
14. 60 frames a second means 16.7 ms per frame. First measure, then fix the one most expensive cause, then measure again. Look at the slow frames (p95, p99), not the average.

## Checks
| Criterion | How |
|---|---|
| The full circle: start, play, lose, win, again | go through it in the running game, a screenshot before and after a press |
| The main action is fun without effects | switch them off and play |
| The level can be completed | complete it or check by calculating the jump |
| Save, close, open; a broken file | check both cases |
| Frames in the heaviest scene | three measurements, p95 |
| In a browser: 1024×600 and a phone both ways up | screenshots, control by finger |
| A person understands what to do without hints | let them play and stay silent; without one, "not checked" |

## Sources
All: gamedev-skills/awesome-gamedev-agent-skills (Apache-2.0).
1. prototype-fast, game-loop.
2. game-feel.
3. level-design.
4. save-systems.
5. performance-optimization, web-game-playtest.
