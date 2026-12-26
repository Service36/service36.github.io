---
layout: note
title: "iPhone 15 Pro Max: half-screen white glow after impact"
lang: en
device: other
source_url: "https://service36.ru/blog/251126-iphone-15-pro-max-polovina-ekrana-belaya-voronezh/"
date: "2026-11-25"
---

An iPhone 15 Pro Max came in for a diagnostic booking: after an impact the phone had developed black spots in a corner of the display, and later one half of the screen stopped showing an image while still lighting up white. The other half still displayed normally.

The history of the impact plus the black spots pointed to mechanical damage of the OLED panel itself, so there was little to diagnose on the bench. The article spends most of its length on why a damaged panel behaves this way rather than simply going dark.

Key technical points from the write-up:

- The 6.7" Super Retina XDR panel (2796 × 1290, ProMotion, up to 120 Hz) uses a flexible AMOLED matrix with an LTPO backplane; each subpixel emits light on its own, with no separate backlight.
- Black spots after a drop indicate damage to the panel itself — destroyed emissive layers, damaged driving transistors, electrodes or conductive traces, and loss of the encapsulation layer that protects organics from oxygen and moisture. That is why the dark area tends to grow over time; the colloquial "ink spreading" description is misleading, since nothing liquid actually spreads.
- A white glowing region appears when supply reaches the emissive elements and they still emit, but the control circuitry is broken. Cited engineering literature describes a damaged gate/scan line breaking control of subsequent rows, and pixel circuits left in a state where excess current flows through the OLED element after initialization.
- Because control lines are distributed across groups of rows and columns, a small corner impact can knock out an entire half of the image.

The author notes these publications explain physically possible failure mechanisms, not the actual schematic of this panel; without inspecting the damaged matrix, the exact failed control circuit cannot be identified.

Repair: full display module replacement. The customer originally wanted an ORIG FOG module (original-type OLED in a third-party assembly), where calibration and image quality can vary between units; a compatible Soft AMOLED with a claimed 120 Hz refresh was fitted instead. Job completed the morning after intake.

![IMG_3368](https://service36.ru/wp-content/uploads/IMG_3368-scaled.jpg)

[Full original case in Russian](https://service36.ru/blog/251126-iphone-15-pro-max-polovina-ekrana-belaya-voronezh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3368-scaled.jpg)
