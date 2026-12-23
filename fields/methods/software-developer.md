# Software developer: methods

## Test first
<!-- words: test, tdd, тест -->
List the cases: the ordinary one, the limits, bad input. Take one. Write its test, run it and see it fail for the expected reason. Write the least code that makes it pass. Run all tests, then tidy up while they stay green. Next case. A defect is handled the same way: first a test that shows it. Do not weaken a test to make it pass; if it is wrong, say why.

## Simplification
<!-- words: simplify, refactor, clean, упрост, упрощ, рефактор, почисти -->
See the tests pass first; without tests, write a few on what the code does now. Then small steps, a test run after each: remove dead code, join copies of the same rule, replace a layer with one user by a direct call, shorten nested conditions with an early return, give clear names. Before removing something strange, find out why it is there. Stop when the next step only moves code around.

## Speed
<!-- words: faster, slow, speed, optimize, optimise, performance, ускор, медлен, быстре, оптимиз, производительн -->
Reproduce the slow case with realistic data and write down the time. Find where it goes with a profiler or the query plan, do not guess. Usual causes: a query inside a loop, a missing index, work done twice, too much loaded at once, waiting one after another. Change the largest one, measure again in the same way, keep the change only if the number moved. A cache comes last and has a rule for when it expires.
