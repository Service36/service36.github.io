---
layout: note
title: "iPhone 12 battery replacement and \"Genuine\" status on iOS 27"
lang: en
device: other
source_url: "https://service36.ru/blog/230926-iphone-12-zamena-akkumulyatora-podlinnoe-ios-27/"
date: "2026-09-23"
---

A routine battery replacement on an iPhone 12 turned into an experiment with how the current iOS build handles paired batteries.

**Setup and options**

The author offers several battery tiers for the iPhone 12: a budget cell with a copy controller (no full authentication, so the phone reports that the battery's authenticity cannot be verified and the parts list shows "Unknown part"), a mid-tier option that avoids the usual "Unable to verify Battery" message, a "Genuine" option that passes Repair Assistant and shows a green checkmark, and new 100% original Apple AASP-channel cells (controller date codes 2024–2025 on the units currently held). The repair in this case used the "Genuine" tier, which is made to look close to 1:1 like a service original — same cell shape, wrap, markings, flex cable and fit, supplied with adhesives, new screws and a plastic pressing plate for seating the cell evenly.

**What the programmer shows**

On a JCID V1SE the new cell reports MCU `JCID_ZX`, 0 cycles and Act_CAP 2873 mAh. The author's point is that the controller type is what gives away the origin of the board, not appearance: without a programmer and knowledge of the markings, the difference is effectively invisible.

**Repair Assistant on iOS 27.0**

After pairing and Finish Repair, the system displayed "This is a genuine Apple part", and the parts history kept the "Genuine" status with a green checkmark. The job took about 1.5 hours.

**An oddity in the phone itself**

The unit is a US model (mmWave antenna window next to the side button), yet inside, the SIM tray, board, display and earpiece speaker were all hand-marked with "M12" — the kind of labeling typical of a reassembly line, used to return parts to the same handset. Despite that, the author found no signs of a typical refurb: the old cell was on original adhesive, no cut-and-resoldered original BMS was present, and no proxy adapter for faking cycle/health data was found. The display also looks original. The combination of conveyor-style markings with no visible part swaps remains unexplained.

**Limitations**

The "Genuine" result here is a diagnostic status produced by pairing, not evidence that the cell is an original Apple part; the author keeps separate stock of true AASP originals for comparison.

[Full original case in Russian](https://service36.ru/blog/230926-iphone-12-zamena-akkumulyatora-podlinnoe-ios-27/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3032-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3034-scaled.jpeg)
![](https://service36.ru/wp-content/uploads/IMG_3039-scaled.jpeg)
