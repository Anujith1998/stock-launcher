# Roadmap

What a Pixel's launcher does, and where this app stands. The first list comes from reading the code, so try each item on a phone before you count on it.

## Already in the code

Home screen

- [x] Pages, grid size, dock, folders, drag and drop
- [x] Long-press menus: app shortcuts, App info, Uninstall, Customize, Open in store
- [x] At a Glance
- [x] Dock search bar with voice and Lens
- [x] Suggested apps, with "Don't suggest app"
- [x] Notification dots
- [x] Swipe down for notifications, double tap to sleep
- [x] Widget picker and resizing

App drawer and search

- [x] Search for apps, their shortcuts and the web
- [x] Contacts, files, phone settings and a calculator in search. These are off until you turn them on in the launcher's own search settings.
- [x] Work profile, private space, archived apps
- [x] Hidden apps

Look

- [x] Themed icons, icon packs, icon shapes
- [x] Hide app names
- [x] Backup and restore

## To build

Easiest first.

- [ ] **Folder name ideas.** Android's code only suggests "Work" or the shared app's name. Lawnchair already sorts apps into categories (`lawnchair/src/app/lawnchair/flowerpot`), so `FolderNameProvider.java` can use those.
- [ ] **Unit conversion in search.** Add a provider next to `CalculatorSearchProvider.kt`.
- [ ] **Tap to place.** Pick "Move", then tap a free spot. The logic exists for screen readers in `LauncherAccessibilityDelegate.java`.
- [ ] **App lock.** Ask for a fingerprint before opening an app from the launcher. It can't stop the app from being opened another way, such as from a notification.
- [ ] **A page on the left.** A page of your own, such as news feeds you choose, because Google keeps Discover for itself (see below).

## Needs root or a phone maker's help

Android gives these only to the launcher built into the phone.

- [ ] **Recent apps screen.** Lawnchair does this on rooted phones with QuickSwitch, on Android 15 and 16.
- [ ] **Split-screen pairs.** They start from the recent apps screen, so they need the same.
- [ ] **Pausing apps.** Needs the `SUSPEND_APPS` permission, which normal apps can't get.
- [ ] **App bubbles from the long-press menu.**

## Only Google can do

- [ ] **Discover on the left page.** Google doesn't officially allow other launchers to show it. Lawnchair's workaround (`FeedBridge.kt`) stopped working after a Google app update in December 2026.
