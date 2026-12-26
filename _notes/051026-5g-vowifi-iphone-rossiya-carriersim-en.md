---
layout: note
title: "CarrierSIM: alternative carrier bundles for 5G and VoWiFi on iPhone in Russia"
lang: en
device: other
source_url: "https://service36.ru/blog/051026-5g-vowifi-iphone-rossiya-carriersim/"
date: "2026-10-05"
---

On iPhones in Russia the hardware may support 5G, VoLTE and Wi-Fi calling while the required Settings entry never appears, because iOS resolves features through the operator **carrier bundle** rather than the modem alone. The chain is: iPhone hardware + iOS capabilities + carrier bundle + operator network + per-number provisioning.

**CarrierSIM** is an open-source GitHub tool that maps a SIM (by IMSI) to a different, already Apple-signed bundle present inside iOS. Defaults are `Vodafone_hu` for most Russian SIMs and `Vodafone_ro` for MTS Russia; menu item 7 allows manual selection of other bundles such as `Nova_is`, `MTS_ua`, `Telia_az`. It does not patch signed system bundles in the read-only `/System/Library/Carrier Bundles/iPhone/`; it works from the user directory `/var/mobile/Library/Carrier Bundles/iPhone`, telling CommCenter which signed bundle to use for that SIM. No jailbreak is needed — it relies on iPhone sync mechanisms and AirTraffic, with the phone connected to a Mac, Windows or Linux machine and trusted.

As of 5 October 2026, Apple's European table lists only Beeline and MTS for Russia (LTE, VoLTE, Wi-Fi Calling; no 5G). MegaFon, Yota and T2 are absent. T2 launched commercial 5G in September 2026 in seven cities (Moscow, Saint Petersburg, Volgograd, Yekaterinburg, Chelyabinsk, Perm, Krasnoyarsk) and states that iPhone does not register in its 5G network due to manufacturer restrictions.

With MCC 250 and `Vodafone_hu`, the project exposes NR bands `n1, n3, n7, n8, n20, n38, n40`; **n78 and n79 stay unavailable**, since regional NR restrictions come from the signed GRI in `Default.bundle`, which CarrierSIM does not modify.

Verification is via Field Test (`*3001#12345#*`): NR entries are prefixed `n` (e.g. `n7`, `n40`), LTE ones `b`. In one practical test an iPhone 13 Pro Max on Beeline registered in IMS over Wi-Fi, showing "beeline — Wi-Fi".

Limitations: no 5G without a 5G modem, no coverage where the operator has none, no forced IMS on a number, and a visible 5G or Wi-Fi calling toggle does not guarantee real registration. Project remains experimental; supported range is iPhone 12–18, iOS 17–27.0.1 and iOS 27.2 beta 2.

[Full original case in Russian](https://service36.ru/blog/051026-5g-vowifi-iphone-rossiya-carriersim/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_1257-scaled.png)
