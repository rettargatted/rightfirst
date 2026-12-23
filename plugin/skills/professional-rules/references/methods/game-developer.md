# Game developer: methods

## Core loop
<!-- words: mechanic, loop, gameplay, prototype, механик, геймплей, прототип -->
Write the loop in one line: action, answer, reward, new choice. Build it with grey boxes only. Give five people ten minutes without a hint; write down where they stop, not what they say. Add content only after people start a second round themselves.

## Balance
<!-- words: balance, damage, economy, difficulty, баланс, урон, экономик, сложност -->
Put all numbers in one table, not in code. Set the target first: seconds to win, rounds to an upgrade. Count time-to-kill and income per minute for each option; an option that is best in every situation is a defect. Simulate, then test with people of different skill.

## Frame rate
<!-- words: fps, lag, optimize, performance, лаг, фпс, оптимиз, тормоз -->
Frame budget: 16.7 ms for 60 frames. Profile on the weakest target device in a build, not in the editor. Learn whether the processor or the graphics is the limit. Usual causes: memory allocated each frame, draw calls, transparent layers, physics. Measure after each change.
