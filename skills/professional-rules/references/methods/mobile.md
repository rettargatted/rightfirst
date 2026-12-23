# Mobile developer: methods

## New screen
<!-- words: screen, navigation, экран, навигац, swiftui, compose, flutter -->
Name the one job of the screen. Draw all states: first run, empty, loading, offline, error. Follow the platform's own navigation and touch sizes (44 pt, 48 dp). Check the large system font, dark mode, a small phone, rotation, return from the background.

## Release to a store
<!-- words: store, release, review, publish, testflight, эпстор, стор, релиз, публикац, модерац -->
Check the store's current rules on the day. Prepare: version and build number, privacy answers that match real data use, reasons for each permission, screenshots, a test account for the reviewer, account deletion if there is sign-up. Release in stages and watch crashes before the full share.

## Crash
<!-- words: crash, freeze, вылет, краш, завис, падает -->
Take the symbolicated trace, version, device, system. Reproduce on that system. Look first at work on the main thread, a screen already closed, missing permission, lost network. Fix the cause, add a test, compare the crash-free share after release.
