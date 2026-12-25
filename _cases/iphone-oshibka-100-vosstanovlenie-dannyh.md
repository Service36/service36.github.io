---
layout: case
title: "Ошибка 100 (06A6.0064) при обновлении iPhone 13: восстановление через модифицированный idevicerestore"
description: "Коротко: можно ли восстановить iPhone после ошибки 100 без потери данных? В моём случае получилось. После неудачного обновления iPhone 13 до iOS 27.2.1 через Finder телефон перестал загружаться и оказался в режиме восстановления. Причиной ошибки 100 (06A6.0064) стала нехватка свободного пространства при установке системного компонента Cryptex. С помощью модифицированной утилиты idevicerestore удалось завершить обновление и […]"
lang: ru
device: other
canonical_url: "https://service36.ru/blog/iphone-oshibka-100-vosstanovlenie-dannyh/"
date: "2026-12-01"
---

## Ситуация

Неудачное обновление iPhone 13 (iOS 26.3 → iOS 27.2.1, build 24B156) через Finder на Intel MacBook (macOS Sonoma 14.8.7). Телефон перестал загружаться и перешёл в Recovery Mode. Ошибка: **100 (06A6.0064)**.

Причина: нехватка свободного пространства при резервировании места для системного компонента Cryptex. К моменту обновления на телефоне оставалось менее 6 ГБ (после того как пользователь установил PUBG, свободное место сократилось с ~15 ГБ до <6 ГБ).

## Диагностика

Журнал обновления (`~/Library/Logs/iPhone Updater Logs/`):


Checkpoint 0x6A6 (install_splat)
failed with result: 100

Transfer: Failed preallocation of 6178209792 bytes
for /mnt9/cryptex1/current/os.dmg

Transfer: Failed preallocation due to space.
No hope in this succeeding, bailing.

CHECKPOINT FAILURE:(FAILURE:100)
[0x06A6] install_splat


Внутренние расчёты установщика:


Size of Cryptex1,SystemOS is 5892 MB

SpaceNeededForRestore: 2577 MB
ContainerFreeSpace: 3130 MB

Sufficient space available for upgrade install


Установщик ошибочно считает пространство достаточным, но при фактическом резервировании в APFS операция завершается ошибкой. Ошибка программная — признаков неисправности NAND не обнаружено.

## Решение

Модифицированный idevicerestore (патч разработчика 3SENN) позволяет передать телефону увеличенное расчётное значение размера Cryptex. Это заставляет установщик обнаружить нехватку пространства раньше и запустить штатную процедуру освобождения места в iOS. Реальный размер системного образа при этом не меняется — используется обычная подписанная Apple прошивка IPSW.

### Параметры

| Параметр | Значение |
|---|---|
| Реальный размер Cryptex | 5892 MiB |
| SpaceNeededForRestore | 2577 MB |
| ContainerFreeSpace | 3130 MB |
| Расчётный запас | 150 |
| **Итоговый заявленный размер** | **6595 MiB** |

Формула: `5892 + (3130 - 2577) + 150 = 6595`

Передаётся через переменную окружения:


IDEVICERESTORE_CRYPTEX_SIZE_MIB=6595


> Значение 6595 MiB — для конкретного случая. Для другого устройства необходимо рассчитывать отдельно с помощью `suggest_cryptex_size.py` из проекта 3SENN.

### Конфигурация


idevicerestore 1.0.0-276-g60192e9-dirty
libirecovery 1.4.0
libtatsu 1.1.1

Device: iPhone14,5 / d17ap
iOS: 27.2.1
Build: 24B156


Исходный код: ревизия `60192e9` проекта idevicerestore + патч 3SENN. Прошивка — оригинальный IPSW-файл, ранее загруженный Finder.

## Результат

iOS обновлена, пользовательские данные сохранены. Телефон работает штатно.

## Ссылки

- [Проект 3SENN по восстановлению iPhone с заполненным хранилищем](https://github.com/3SENN/iphone-stuck-in-recovery-full-storage)
- [idevicerestore](https://github.com/libimobiledevice/idevicerestore)
- [Обсуждение ошибки install_splat](https://github.com/libimobiledevice/idevicerestore/issues/734)
- [Техническое объяснение механизма](https://github.com/3SENN/iphone-stuck-in-recovery-full-storage/blob/main/docs/how-it-works.md)

[Полный кейс на service36.ru](https://service36.ru/blog/iphone-oshibka-100-vosstanovlenie-dannyh/)

## Фото ремонта

![](https://service36.ru/wp-content/uploads/error100.jpg)
