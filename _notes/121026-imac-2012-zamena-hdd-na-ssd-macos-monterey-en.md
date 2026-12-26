---
layout: note
title: "iMac 2012 HDD-to-SSD upgrade with macOS Monterey via OpenCore Legacy Patcher"
lang: en
device: other
source_url: "https://service36.ru/blog/121026-imac-2012-zamena-hdd-na-ssd-macos-monterey/"
date: "2026-10-12"
---

A 21.5" iMac Late 2012 (A1418, iMac13,1) arrived with boot problems and severe slowdowns, with roughly half a terabyte of documents still on the internal drive.

The first priority was getting the machine to boot so the owner could recover data. The system had macOS Catalina on APFS; boot and installation were troublesome, but access was eventually restored and about 500 GB of documents was transferred off the machine.

Even with Mojave installed afterwards, the machine remained unbearably slow — opening a plain folder could take so long it looked like a hang, and the drive periodically clicked. The stock Apple ST1000LM024 1 TB 5400 rpm HDD was pulled and checked separately. SMART showed 10,255 power-on hours, 2,611,905 head-parking cycles (against a rated mechanism life of about 600,000), 36,413 power-on counts, 5 unstable sectors and 51,249 logged ATA errors, plus a read-error history.

On 10 October a full overwrite and surface scan was run, taking about seven hours. No bad blocks appeared, unstable sectors dropped from five to zero, no reallocated sectors were created and no new ATA errors were logged during the test. The drive still worked, but given its age, the error history and the real-world slowdowns, it was not kept as the system disk.

It was replaced with a Samsung SATA SSD SM841N 256 GB (pre-checked for health and wear). macOS Monterey 12.7.6 was then installed via OpenCore Legacy Patcher, since Catalina is the last officially supported release for this model. The system boots and runs from APFS, the drive is detected over SATA and reports "Verified" in SMART.

The result is noticeably more responsive for everyday tasks, though the Ivy Bridge CPU, 8 GB of RAM and GT 640M remain unchanged. Total time: about two days.

[Full original case in Russian](https://service36.ru/blog/121026-imac-2012-zamena-hdd-na-ssd-macos-monterey/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_3128-scaled.jpg)
