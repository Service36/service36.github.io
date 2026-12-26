---
layout: note
title: "MacBook Pro A2159 battery replacement with a compatible A2171 cell"
lang: en
device: other
source_url: "https://service36.ru/blog/0911-macbook-pro-a2159-zamena-akkumulyatora-voronezh/"
date: "2026-11-09"
---

A MacBook Pro 13" 2019 (A2159, two Thunderbolt 3 ports) came in with a clear power symptom: it ran normally from the charger but shut down the moment the cable was unplugged.

## Diagnostics

Battery information in macOS Sequoia reported **508 cycle count**, **4053 mAh full charge capacity** and a "Service Recommended" state. The factory cell for this model is the A2171, rated at 5100 mAh / 58.2 Wh, so the arithmetic left roughly 79.5% of original capacity — yet in practice the pack could no longer carry the machine without external power.

## Repair

The battery was disconnected from the logic board, along with the separate small data cable for the battery controller (BMU), and the old pack was removed; its cells are glued to the enclosure. The pack itself is several cells joined to a shared controller board.

The replacement installed was a **compatible A2171 cell reproducing the original markings**, not a verified genuine Apple part. The author notes that Apple does not make its own cells — suppliers include Desay and Simplo — and that compatible packs often copy original labels and controller data, so a marking alone proves nothing. The old pack here reported `DSY` (Desay); the new one reports `SMP` (Simplo). Apple's own service procedure for the A2159 calls for replacing the whole top case (battery plus keyboard and other parts in one assembly), and genuine removed-from-service Apple packs on the parts market are used units with unknown remaining life.

## Result

After installation macOS reports 5100 mAh full charge capacity, 1 cycle count and "Normal"; the battery is detected and charges. The top case, keyboard and other working components stayed in place. Long-term capacity retention is still unknown — only use will show.

[Full original case in Russian](https://service36.ru/blog/0911-macbook-pro-a2159-zamena-akkumulyatora-voronezh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3281-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3283-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3284-scaled.jpeg)
