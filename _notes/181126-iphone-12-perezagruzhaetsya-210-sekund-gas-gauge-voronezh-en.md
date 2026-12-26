---
layout: note
title: "iPhone 12 reboot loop from battery gas gauge communication loss"
lang: en
device: other
source_url: "https://service36.ru/blog/181126-iphone-12-perezagruzhaetsya-210-sekund-gas-gauge-voronezh/"
date: "2026-11-18"
---

An iPhone 12 came in for a battery replacement, but the fault was already visible before the repair started: the phone rebooted on its own roughly every 210 seconds, showed 0% battery health, and intermittently stopped detecting the battery at all. According to the owner, the problems began about a week after purchase, and the phone had been sold as a nearly new display unit.

Diagnostics and the `panic-full` logs pointed to a group of battery-communication errors:

- `Gas Gauge` — the controller the system reads battery state from
- `Missing sensor(s): TG0B TG0V` — required battery-circuit sensor readings absent
- `thermalmonitord` — the system service that must receive those readings
- `userspace watchdog timeout` — forced reboot when the service stops passing its checks

In the diagnostic data the battery appeared as Unknown, with maximum capacity and cycle count unavailable.

The author suspected the battery controller or an installed proxy flex (Tag-On Flex), since from iPhone 11 onward battery data cannot simply be rewritten without keeping the original BMS identification. That suspicion was not confirmed: the exact fault inside the removed battery assembly was never isolated, which would have required additional work on the flex and controller.

Since the customer wanted a new battery anyway, the old unit was not repaired. A new battery was connected in diagnostic mode before final assembly: the system detected it normally, the reboot loop stopped, and no new kernel panics appeared. Pairing via Repair Assistant gave the battery a "Genuine" status in iOS — a status shown by this particular device after the repair, not confirmation of the part's supply channel. Charging via Power Delivery worked normally afterwards. Total repair time: 40 minutes.

![](https://service36.ru/wp-content/uploads/IMG_3352-scaled.jpeg)

![](https://service36.ru/wp-content/uploads/IMG_3353-scaled.jpeg)

![](https://service36.ru/wp-content/uploads/IMG_3355-scaled.jpeg)

[Full original case in Russian](https://service36.ru/blog/181126-iphone-12-perezagruzhaetsya-210-sekund-gas-gauge-voronezh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3352-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3353-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3355-scaled.jpeg)
