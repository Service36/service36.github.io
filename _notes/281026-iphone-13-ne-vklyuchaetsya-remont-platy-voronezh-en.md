---
layout: note
title: "iPhone 13 no power and no charge: Tigris U4000 replacement and charging circuit repair"
lang: en
device: other
source_url: "https://service36.ru/blog/281026-iphone-13-ne-vklyuchaetsya-remont-platy-voronezh/"
date: "2026-10-28"
---

An iPhone 13 arrived completely dead: no power-on, no response to a Lightning cable and no reaction to wireless charging. It had already been to other shops, where the client was told the problem was the sub-board, and those attempts changed nothing.

**Initial diagnostics**

- USB tester over Lightning: about 0.02 A at 5 V — essentially nothing.
- Wireless charging: no proper initialization, tester showed roughly 0.04 A and stopped there.

On the iPhone 13, wired and wireless charging use different circuits, so one can still work while the other is faulty. Here both were dead.

**Board-level findings**

The opened phone showed clear signs of previous board work: removed thermal pads, lifted shields. After separating the logic board, damage was found on the USB input side. The charging controller **Tigris U4000 (338S00770-B0)** had a blown input stage, and a 10 Ω resistor in the **PP_VAR_USB_RVP** line was also damaged. The pattern suggested something bad coming in over USB power; the client later confirmed the phone had been charged with various chargers, including car chargers.

**Repair**

The underfill around U4000 was extremely hard, and the area had to be cleaned several times before the pads were ready. The Tigris was replaced and the board reassembled — the phone started booting, but charging still did not appear. A different Lightning sub-board flex made no difference, so the fault stayed on the board. A shorted capacitor next to the charging controller was found and replaced, after which charging worked.

**Result**

Standard 5 V charging, 9 V USB Power Delivery fast charging, wireless and MagSafe all work. The battery had 67% remaining capacity, so it was replaced separately and paired through Repair Assistant, showing as a genuine part. Diagnostics passed: display, Face ID, sensors, Wi-Fi, MagSafe and wireless charging. Charged to 100% and returned to the client.

The original logic board stayed in the phone — no board replacement was needed.

[Full original case in Russian](https://service36.ru/blog/281026-iphone-13-ne-vklyuchaetsya-remont-platy-voronezh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/images.jpg)
![](https://service36.ru/wp-content/uploads/IMG_3250-scaled.jpg)
