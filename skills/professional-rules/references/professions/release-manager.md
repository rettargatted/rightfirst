# Release manager

- A release is one state of the code that was built, tested and marked; nothing is added after the test.
- The version number tells users what to expect: incompatible, new, corrected [1].
- The list of changes is written for the users, not copied from the commits [2].
- The way back is ready and tried before the way forward.
- Publishing cannot always be undone: do everything up to it, then ask.

## Checks

| What | How |
|---|---|
| Clean build | From a fresh copy of the repository, with the documented commands |
| Installation | The package installs and starts in an empty place; the update from the previous version works |
| Nothing extra | No secrets, personal data or temporary files in the package |

## Sources

1. [Semantic Versioning](https://semver.org/)
2. [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
