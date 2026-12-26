---
layout: note
title: "iPhone: checking Apple accounts after a bank app is installed for you"
lang: en
device: other
source_url: "https://service36.ru/blog/chto-proverit-posle-ustanovki-bankovskih-prilozheniy-na-iphone/"
date: "2026-12-24"
---

A short technical note on a case that surfaced in a Threads post: an iPhone user started receiving repeated Apple ID sign-in prompts after having banking apps installed on the device in a bank branch. Changing the password several times did not stop the notifications, which reportedly kept arriving at intervals of roughly ten minutes and varied with the time of day.

The only concrete detail mentioned in the thread was an unfamiliar email address in the comments. One commenter suggested that a second Apple account, used to download the app, may have remained on the device; another user relayed a support recommendation to go back to the branch. The exact source of the prompts cannot be determined from the published thread — there is no basis for claiming the bank obtained access to the customer's iCloud, that an iOS bug was the cause, or that signing in only for purchases necessarily triggers such prompts.

The article's practical point is the separation Apple documents between the main Apple account (iCloud, backups, Find My, activation lock) and the separate account used in Media & Purchases (App Store downloads, purchases, media). Signing in on the purchases account alone does not hand over control of Find My; the risk case is a foreign account at the top of Settings with Find My attached, which raises remote lock and erase risk.

Checks described: the account shown at the top of Settings, the Media & Purchases section (sign-out happens inside it, not via the global sign-out button), Find My and the device list, trusted numbers and recovery options, configuration profiles / VPN / device management, certificate trust settings, and per-app permissions.

Limitations noted: Apple's approximate login location is network-based and cannot identify a branch or employee; a working banking app may not be re-downloadable, so deleting it is discouraged; a password change alone may be insufficient if prompts relate to the secondary account.

[Full original case in Russian](https://service36.ru/blog/chto-proverit-posle-ustanovki-bankovskih-prilozheniy-na-iphone/)

## Repair photos

![](https://service36.ru/wp-content/uploads/Проверка-безопасности-аккаунта-на-iPhone.jpg)
