---
layout: note
title: "iOS update urgency after the November 2026 iPhone attack wave"
lang: en
device: other
source_url: "https://service36.ru/blog/vzlom-iphone-obnovlenie-ios-bezopasnost/"
date: "2026-11-30"
---

On 27 November 2026 Pavel Durov warned that iPhone owners running outdated iOS versions are facing mass attacks, with Telegram beginning to push update notices. In some cases, according to the article, simply opening a malicious web page may be enough to compromise a device.

The author stresses an important limitation: Telegram has not published a full technical report on the November wave, so the specific vulnerability cannot be named, the number of victims cannot be established, and it cannot be claimed that a single flaw caused all the break-ins. Attacks of this kind on iOS have, however, been repeatedly confirmed by independent security researchers.

The mechanism described is a chained one. WebKit — the engine behind Safari and many in-app web views — processes untrusted content inside a sandbox, so full compromise typically requires several linked vulnerabilities: a browser engine bug, a sandbox escape, and further flaws in system protections. Patching even one key link can break a known attack chain. For some web attacks the user does not need to install anything; the vulnerable component just has to process crafted web content.

Version guidance given in the article (as of 30 November 2026): iOS 27.2.1 for iPhone 11 and newer plus SE 2020/2022, iOS 26.7.3 for the iOS 26 branch, iOS 18.7.12 for XR/XS/XS Max — these were released on 9 November 2026. iOS 16.7.16 (iPhone 8/X) and iOS 15.8.8 (iPhone 6s/7/SE 1) date from 11 May 2026. Older branches such as iOS 13–14 and iOS 17.0–17.2.1 fall within the known Coruna attack range, a research topic published by Google Threat Intelligence Group on 3 March 2026; iOS 18.4–18.7.6 is described as a DarkSword range of interest. Priority labels are the author's editorial assessment, not an official list.

[Full original case in Russian](https://service36.ru/blog/vzlom-iphone-obnovlenie-ios-bezopasnost/)

## Repair photos

![](https://service36.ru/wp-content/uploads/updateios2721.jpg)
