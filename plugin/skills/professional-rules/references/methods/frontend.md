# Frontend developer: methods

## Speed of a page
<!-- words: slow, speed, performance, core web vitals, lcp, inp, cls, медленн, тормоз, скорост, быстре -->
Measure on a phone profile before touching code; note LCP, INP, CLS. Fix in this order: largest image or font on the first screen, blocking scripts, long tasks over 50 ms, layout shifts from media without size. One change, one new measurement. Goal: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1. Report before and after.

## Component from a design
<!-- words: component, button, modal, dropdown, figma, компонент, кнопк, модал, меню -->
List the states first: empty, loading, error, long text, disabled, focus. Take sizes and colours from the project's variables. Use the native element before a custom one. Keyboard: Tab reaches it, Escape closes it, focus returns. Check at 320 px and at 200% zoom.

## Form
<!-- words: form, validation, input, форм, поле, валидац -->
One label per field, right input type and autocomplete. Check on leaving the field, not on each letter; the error stands by the field and says how to fix it. Keep what was typed after a failure. Block a double submit. Test: empty, too long, pasted, slow network, server refusal.
