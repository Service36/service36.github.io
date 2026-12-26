---
layout: note
title: "iPhone 14 stuck at 1%: faulty battery BMS proxy board"
lang: en
device: other
source_url: "https://service36.ru/blog/29-09-26-iphone-14-pokazyvaet-zaryadku-no-protsent-ne-rastet/"
date: "2026-09-29"
---

An iPhone 14 came in with a charging fault: the device had stopped charging completely that day, and before that it kept dropping to 1% and charged poorly. Interestingly, the phone was first logged as an iPhone 13 and only later turned out to be a regular iPhone 14 — it did not affect the diagnosis.

**Symptoms and measurements**

With a charger connected, current was roughly 0.16 A at about 5 V, then it fell to zero. The phone sometimes booted and displayed 1%, and iOS reported that a charger was connected — the charging icon appeared, but the battery was not actually taking a charge.

**What was found**

After opening the phone, it turned out to be a REF unit, i.e. a refurbished device. On its battery, in addition to the original BMS, an extra proxy board had been installed. Such boards sit between the BMS and the phone and can be programmed so that a restored device reports full capacity and a low cycle count, making the battery look new to the system.

**Diagnosis and repair**

A known-good battery was connected first: charging immediately became normal, which narrowed the fault to the installed battery rather than the phone or its charging circuit. The proxy board was then desoldered, and the original battery was reconnected — without the proxy it accepted charge normally again. No battery replacement was needed. The phone was reassembled, warmed, and re-checked; a control charge reached 81%, confirming the result beyond the tester reading (about 0.97 A at roughly 4.72 V).

The fault was not the connector, the charging controller on the main board, or the cell itself, but the small additional board installed during the phone's earlier refurbishment.

[Full original case in Russian](https://service36.ru/blog/29-09-26-iphone-14-pokazyvaet-zaryadku-no-protsent-ne-rastet/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3081-scaled.jpg)
![](https://service36.ru/wp-content/uploads/IMG_3080-scaled.jpg)
