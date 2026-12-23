# Release manager: methods

## Release
<!-- words: release, publish, ship, version, релиз, выпуск, версии, опублик -->
See what changed since the last mark: `git log <last>..HEAD`. Choose the number by the most serious change. Run all tests and a clean build. Write the changes: added, changed, corrected, removed, what the user has to do. Raise the number everywhere it is named, look through the package for secrets, install it in an empty place. Then show the person what will be published and where, and wait for the yes.

## Update of dependencies
<!-- words: dependenc, packages, upgrade, update, зависимост, пакет, обнов -->
List what is behind and split it: security, small, major. The lock file is saved first. Small ones together, each major one alone: read its notes on incompatible changes, find where the project uses them, change, test, commit. A package nobody calls is removed instead. Do not raise a version only for the number; name what was left behind and why.

## Urgent correction
<!-- words: hotfix, rollback, revert, urgent, откат, хотфикс, срочн, вернуть -->
First stop the harm: return the previous version if that is safe for the data, otherwise switch the function off. Then the smallest correction from the released state, not from unfinished work, with a test that shows the defect. Release it the usual way, watch the figures that showed the failure. Bring the correction back into the main branch. Write down what let it through.
