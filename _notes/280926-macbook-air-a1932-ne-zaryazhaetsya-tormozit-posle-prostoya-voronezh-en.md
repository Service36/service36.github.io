---
layout: note
title: "MacBook Air A1932: dead A1965 battery after long storage, charging and throttling restored"
lang: en
device: other
source_url: "https://service36.ru/blog/280926-macbook-air-a1932-ne-zaryazhaetsya-tormozit-posle-prostoya-voronezh/"
date: "2026-09-28"
---

A MacBook Air A1932 came in after roughly two years of sitting unused. It booted from the charger, but the battery would not charge at all, and the machine itself ran extremely slowly — everything opened with a long delay, which looked like throttling caused by the battery problem.

The 61W USB-C adapter was detected normally, so the battery state was the first thing checked. Power information showed only 60 cycles, 0 mAh remaining, 0 mA current and 4060 mV, with macOS reporting "Replace Now" and no charging taking place. The controller still reported a calculated full charge capacity of 3978 mAh, but that figure was meaningless in this state — the pack simply was not accepting a charge.

The pack uses a BQ20Z451 controller, so an MBRT unlock with cell balancing was considered as a recovery option. After opening the machine, though, the cells were no longer the soft, healthy ones they should be: physical changes had started under the outer wrap and the cells had begun to swell. Unlocking the controller and topping up the cells would not have produced a reliable battery, so a full replacement was agreed with the client.

Replacing the battery on an A1932 requires a full teardown of the lower case — speakers out, trackpad assembly freed — before the pack can be worked on. The old A1965 was removed and a new compatible A1965 installed. Note that a separate genuine battery for this model is not sold on its own: through the authorized channel the original cell comes as part of the top case, so the part fitted here is a compatible replica.

After reassembly the new pack was read correctly: 4955 mAh full charge capacity, 1 cycle. Charging showed "Charging: Yes" at 904 mA and 11768 mV, with the MacBook drawing about 46.9 W on a USB tester. The previous severe slowdowns and throttling were gone, and normal performance returned along with working charging.

[Full original case in Russian](https://service36.ru/blog/280926-macbook-air-a1932-ne-zaryazhaetsya-tormozit-posle-prostoya-voronezh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3073-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3074-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3075-scaled.jpeg)
