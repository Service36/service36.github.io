---
layout: note
title: "iPhone 14 impact: rear camera replacement and failed Face ID diagnosis"
lang: en
device: other
source_url: "https://service36.ru/blog/1808-iphone-14-face-id-kamera-posle-udara-voronezh/"
date: "2026-08-18"
---

An iPhone 14 arrived after a heavy impact: the rear glass was shattered almost completely, with pieces missing around the camera area. Of the two rear cameras, only the wide-angle lens still opened; the main rear camera did not start at all. The rear housing and the rear camera module were replaced, and after the required system configuration the phone identified the installed camera as a genuine part ("Genuine" in Parts and Service History, repair date 18 August 2026).

Before the repair, Apple Service Diagnostics was run, and the phone then reported that Face ID was unavailable. Stolen Device Protection was enabled, so several protected operations required biometric authentication and could not be completed with the passcode alone — which made the data-recovery risk much higher than in a normal glass or display job. The owner also did not remember the Apple Account password.

Diagnostics showed that Face ID was not just a software issue. In Mobile Resource Inspector the TrueDepth nodes were detected and Face ID began initializing, but in portrait mode the front camera kept showing "Move Closer": the RGB camera saw the face while TrueDepth produced no valid depth map. Reading the TrueDepth components with a programmer left the **IR Camera** field empty, while the distance and ambient light sensors were read; the dot projector's Lattice field returned an invalid value instead of normal data. Power and signal lines for the IR camera were checked and found intact, so the fault was inside the module itself.

The original dot projector was tested on a JCID V1SE with an adapter for this series: `IIC Abnormal`, `NTC Abnormal`, `0 mA` consumption, test points B, D and F marked `NG`, and `The FPC function is abnormal!`.

A donor IR camera swap does not restore Face ID on the iPhone 14 — Apple's official front-camera reuse path starts with the iPhone 16 line. With both the projector and the IR camera faulty, further Face ID repair was abandoned as pointless.

[Full original case in Russian](https://service36.ru/blog/1808-iphone-14-face-id-kamera-posle-udara-voronezh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_2911-scaled.webp)
![](https://service36.ru/wp-content/uploads/IMG_2907-scaled.webp)
