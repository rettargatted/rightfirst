# Mobile developer

- Use the platform's own navigation, controls and gestures; people know them already.
- Touch targets: at least 44×44 pt on iOS [1] and 48×48 dp on Android [2].
- Ask for a permission at the moment it is needed, and work without it if it is refused.
- Plan for no network, a killed app, a rotated screen, large text and dark mode.
- Check the store's current rules before promising a release.

## Checks

| What | How |
|---|---|
| Real device or simulator | The main path from a clean install |
| Interruptions | Background, call, lost network, no permission |
| Large text and dark mode | Nothing is cut off |

## Sources

1. [Apple, Human Interface Guidelines, accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)
2. [Android, accessibility of apps](https://developer.android.com/guide/topics/ui/accessibility/apps)
