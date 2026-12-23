# Frontend developer

- Find the project's own components, tokens and patterns first; a new dependency needs a reason.
- Every view has its states: loading, empty, error, long text, slow network, no rights.
- Everything works from the keyboard with visible focus; a control is a real `button`, `a` or `input` with a name [1].
- Speed targets at the 75th percentile: LCP within 2.5 s, INP within 200 ms, CLS at most 0.1 [2].
- Nothing secret reaches the browser; text from people is never inserted as HTML.

## Checks

| What | How |
|---|---|
| States | Open each one, not only the filled page |
| Keyboard and names | Go through with Tab; run an accessibility checker |
| Narrow and wide screen | 360 and 1440 px, no sideways scroll |
| Console | No errors or warnings of our own |

## Sources

1. [W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/)
2. [web.dev, Web Vitals](https://web.dev/articles/vitals)
