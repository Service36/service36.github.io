---
layout: note
title: "iPhone 13 error 100 (06A6.0064): recovering data with a patched idevicerestore"
lang: en
device: other
source_url: "https://service36.ru/blog/iphone-oshibka-100-vosstanovlenie-dannyh/"
date: "2026-12-01"
---

A quick pre-sleep update of an iPhone 13 (iPhone14,5) from iOS 26.3 to iOS 27.2.1 (24B156) via Finder on an old Intel MacBook failed with **error 100 (06A6.0064)**, leaving the phone in Recovery Mode with no working boot.

**Diagnosis.** The updater log in `~/Library/Logs/iPhone Updater Logs/` showed the failure at `install_splat`:


Checkpoint 0x6A6 (install_splat) failed with result: 100
Transfer: Failed preallocation of 6178209792 bytes for /mnt9/cryptex1/current/os.dmg
Transfer: Failed preallocation due to space.
CHECKPOINT FAILURE:(FAILURE:100) [0x06A6] install_splat


The installer reported `Cryptex1,SystemOS` at 5892 MB, `SpaceNeededForRestore: 2577 MB`, `ContainerFreeSpace: 3130 MB` and "Sufficient space available for upgrade install" — yet APFS preallocation of the Cryptex image failed. The author notes the free space had dropped to under 6 GB (a game had been installed after photos were offloaded), and that the pre-check misjudged available space, so iOS's own storage-cleanup routine never ran. No signs of a NAND fault requiring hardware work were found; the failure was software-side.

**Repair.** Instead of erasing the device, the author used a modified `idevicerestore` (build `1.0.0-276-g60192e9-dirty`, libirecovery 1.4.0, libtatsu 1.1.1) built from revision `60192e9` with 3SENN's patch, on macOS Sonoma 14.8.7. The patch inflates only the *declared* Cryptex size so the installer detects a shortage early and triggers iOS's built-in cleanup; the real image and Apple's signed IPSW (already downloaded by Finder) stay unchanged, with signature verification intact.

The value was computed per device with `suggest_cryptex_size.py`: `5892 + (3130 - 2577) + 150 = 6595`, passed as `IDEVICERESTORE_CRYPTEX_SIZE_MIB=6595`. The update completed and user data was preserved.

**Limitation.** 6595 MiB is specific to this phone; the value must be recalculated for every other device, even the same model.

[Full original case in Russian](https://service36.ru/blog/iphone-oshibka-100-vosstanovlenie-dannyh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/error100.jpg)
