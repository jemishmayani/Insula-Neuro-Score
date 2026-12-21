# Release checklist: five minutes on a real phone

GitHub runs the app on Android emulators for every push (tests.yml, device job) and runs the signed APK on Android 15 before it publishes a release (release.yml). Emulators miss some things a phone shows, such as the real keyboard, print service and gestures. Before telling anyone about a release, install it on a real Android phone and check:

1. **Update:** install the new APK over the last release. It installs as an update, and your settings, hospitals and letterheads are still there.
2. **Start:** the app opens to Home in light mode and in dark mode, with the status bar and the bottom bar in the app's colours and nothing hidden behind them.
3. **Back:** Back closes an open screen or sheet first, then leaves the app from Home. Try both the gesture and the button if the phone has them.
4. **Rotate:** turn the phone to landscape and back on a calculator. Nothing is lost.
5. **A calculation:** score GCS and add it to Case notes; copy the note.
6. **A dose:** open a drug with a weight calculator (for example rocuronium), type a weight, and check the dose and volume.
7. **Consent:** open a procedure, change the operation's name, then Preview and Print / PDF in dark mode. The app does not flash to light mode, and the PDF shows the new name and the hospital letterhead.
8. **Keyboard:** type in a consent field near the bottom of the screen. The field stays visible above the keyboard.
9. **Settings backup:** Settings, History and data, Export settings, then Import settings with the same file.
10. **Updates and offline:** Settings, About, Check for updates says you have the latest version. Turn on aeroplane mode: everything except the update check still works.

Note anything wrong in the release's GitHub page or tell Claude before sharing the release.
