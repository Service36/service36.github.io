---
layout: note
title: "iPhone 13 shut down at 2% and would not boot: battery BMS protection state"
lang: en
device: other
source_url: "https://service36.ru/blog/021026-iphone-13-razryadilsya-do-2-ne-vklyuchalsya/"
date: "2026-10-02"
---

An iPhone 13 arrived with a strange report: the phone had run down to roughly 2%, shut down, and would not start normally afterwards.

**Initial measurements**

On the charger at 5 V the current draw rose to about 0.6 A and then stopped there. A different charger (both standard and fast) and a hard reset changed nothing. The behaviour looked like a genuinely flat battery that could not begin charging.

**Disassembly and battery check**

The display module was removed and the connectors, the lower flex with the charging port and the components on that line were inspected. No obvious fault appeared, and the 0.6 A figure stayed the same.

The battery was then removed and connected to a programmer. It was a replacement unit installed in December, one of the variants sold for software pairing that work without the usual battery warning. It had 337 cycles. The controller reported no meaningful wear: 3438 mAh reported against a 3208 mAh design capacity, i.e. 107% — a figure the author does not treat as real health, while the 337 cycles are considered genuine. Most importantly, the cell read about 4.35 V and 100% charge, so the "dead" battery was in fact nearly full.

**Test result**

With a known-good test battery the iPhone booted immediately and charging current became normal; diagnostics showed no fault in the device. Reinstalling the original battery also produced a normal boot.

**Working hypothesis and outcome**

The main working theory is that the battery's BMS briefly entered a protection state: charge stays inside the cell, but the pack cannot deliver power normally, and full disconnection resets that state. This remains an assumption — the event was not observed, no error flag was read, and the fault had already disappeared. iOS 17.4.1 was still installed and the pairing/calibration for that battery type was not completed as "Genuine Part", but this is considered unlikely with no supporting evidence.

No parts were replaced, since the phone booted and charged normally. It was reassembled and returned to the owner for observation, with no charge taken. If it recurs, the fault should be examined while it is actually present, separating the battery and its BMS from the charging path and the board.

[Full original case in Russian](https://service36.ru/blog/021026-iphone-13-razryadilsya-do-2-ne-vklyuchalsya/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3121-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3122_1-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3123.jpg)
