---
layout: note
title: "MacBook Pro A2485 no power: SOC ROM (U2010) repair and Apple Revive"
lang: en
device: other
source_url: "https://service36.ru/blog/1007-macbook-pro-a2485-ne-vklyuchaetsya-soc-rom-voronezh/"
date: "2026-07-21"
---

A MacBook Pro 16" 2021 (A2485, M1 Pro, logic board 820-02100) arrived completely dead: no response to the power button, no charging over USB-C or MagSafe 3. Battery voltage was still in the normal range, so a deep discharge could be ruled out.

**Diagnostics**

A USB-C power meter showed no normal negotiation — the device stayed at the initial ~5 V with no meaningful current draw and no move to a higher USB Power Delivery profile; in some attempts the connection appeared briefly and then dropped. MagSafe 3 behaved the same way. DFU via the standard key sequence failed, and the machine was not detected by a second working Mac. On the board, input USB-C circuits, resistance to ground on the main rails and standby voltages were checked: no short circuit and no critical load pulling the supply down. Some standby rails were present, but the normal startup sequence never began, so the focus moved from the main power section to the early initialization blocks of the Apple Silicon platform. The author notes that missing USB-C current draw does not by itself mean the port controller is faulty — without initial boot stages, negotiation may not happen either.

**Cause and repair**

U2010, marked SOC ROM on the schematic, is an external low-voltage SPI flash used in the early boot and service chain (not the immutable Boot ROM inside the SoC). It read unstably: the programmer sometimes failed to detect it and repeated reads differed. The contents were dumped several times as backups. A working compatible SPI flash from a donor board was installed (the donor board was already on hand; such chips are not commonly available separately), then solder quality, absence of shorts between pads, U2010 supply and SPI activity were checked under a microscope.

Replacing the chip alone was not enough — DFU still failed via the keyboard. Hardware Force DFU through the service pads SV100 put the machine into the Mac DFU Mode in Finder, after which Apple Revive restored the firmware without erasing user data. The Mac booted normally, USB-C Power Delivery negotiation and charging returned, and user data was intact.

**Outcome**

The unit passed repeated cold starts from full power-off, normal reboots, sleep and wake, plus checks of all USB-C ports, adapter power and charging, with no repeat failures. Repair took 3 days.

[Full original case in Russian](https://service36.ru/blog/1007-macbook-pro-a2485-ne-vklyuchaetsya-soc-rom-voronezh/)

## Repair photos

![](https://service36.ru/wp-content/uploads/IMG_2814.webp)
