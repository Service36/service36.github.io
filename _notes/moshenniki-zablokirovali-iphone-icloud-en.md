---
layout: note
title: "Scam-Driven iCloud Lock on iPhone: Documented Attack Flow and Recovery Options"
lang: en
device: other
source_url: "https://service36.ru/blog/moshenniki-zablokirovali-iphone-icloud/"
date: "2026-12-22"
---

This article is informational only: the author (Denis Konovalov, Apple repair workshop in Voronezh, working on Apple devices since 2008) states up front that he does not handle unlock jobs, account recovery, buyback of locked devices or donor board sourcing.

**Attack pattern.** The victim is pushed to install an app that is missing from the Russian App Store, then asked to sign out of their own Apple account and sign into an account supplied by the scammer. Once Find My is enabled on that account, the attacker can change the password, put the iPhone into Lost Mode, show a message demanding money, and issue a remote erase command.

**Device states described.** A foreign account in Settings (the phone still works normally), Lost Mode, a pending remote erase (executes on the next network connection), a completed remote erase (local user data destroyed), and Activation Lock, which is enabled together with Find My. The device stays physically with its owner; only the digital binding changes hands.

**Recommended immediate actions while the phone still works.** Enable airplane mode and separately confirm Wi-Fi is off, since it can remain active in airplane mode. Do not reconnect to the internet, do not erase or reflash. If the passcode still unlocks the device, copy critical files and create an encrypted local backup via Finder, the Apple Devices app on Windows, or iTunes.

**Limitations noted.** With photo optimisation enabled, originals may exist only in iCloud, so a local backup may not contain everything. The built-in sign-out flow may offer confirmation with the device passcode or "Sign Out but don't erase Data", but the author stresses this cannot be guaranteed on every iPhone.

[Full original case in Russian](https://service36.ru/blog/moshenniki-zablokirovali-iphone-icloud/)

## Repair photos

![](https://service36.ru/wp-content/uploads/iPhone_lock.jpg)
