---
title: "Сервис36.рф — инженерный архив ремонта Apple"
description: "Авторские кейсы диагностики и ремонта iPhone, iPad и Mac, технические заметки и English repair cases. Денис Коновалов, независимый мастер в Воронеже, с 2008 года."
layout: default
lang: ru
---

# Сервис36.рф — инженерный архив ремонта Apple

Меня зовут **Денис Коновалов (Denis Konovalov)**. Я инженер по ремонту техники Apple и владелец независимой мастерской **Сервис36.рф** в Воронеже, Россия. Ремонтирую устройства Apple с 2008 года. Работаю лично: от диагностики и замены компонентов до восстановления оригинальных дисплеев и ремонта системных плат.

Этот архив посвящён реальным ремонтам iPhone, iPad и Mac. Здесь я публикую технические разборы, практические наблюдения, результаты диагностики и ограничения каждого метода. Это документация мастерской, а не каталог услуг, интернет-магазин или сервис записи на ремонт. Сервис36.рф не является авторизованным сервисом Apple.

## Что читать

- [Кейсы ремонта Apple](/cases/) — неисправности, диагностика, выполненные работы и результаты.
- [Технические заметки](/notes/) — отдельные наблюдения, технологии ремонта и англоязычные материалы.
- [Оригинальные статьи в блоге Сервис36.рф](https://service36.ru/blog/) — полные авторские публикации с фотографиями и исходным контекстом.

Основные темы: аккумуляторы и питание, OLED и LCD, переклейка стекла по технологии OCA, Face ID, камеры и датчики, неисправности разъёмов, попадание жидкости и компонентный ремонт плат.

Русскоязычные адаптации из блога ссылаются на оригинальную статью как на канонический первоисточник. Самостоятельные технические заметки и английские версии доступны как отдельные документы. Архив основан на практическом опыте; результаты конкретного ремонта не гарантируют одинакового результата для каждого устройства.

## English repair cases and technical notes

Service36 is an independent Apple device repair workshop in Voronezh, Russia, operated by repair engineer **Denis Konovalov**. I have worked on Apple devices since 2008. This public archive documents real iPhone, iPad and Mac repair cases, practical diagnostic observations, display refurbishment, battery and power faults, and board-level troubleshooting. English adaptations are intended for an international technical audience; original Russian articles are maintained at [service36.ru/blog](https://service36.ru/blog/).

{% assign english_cases = site.cases | where: "lang", "en" | sort: "date" | reverse %}
{% assign english_notes = site.notes | where: "lang", "en" | sort: "date" | reverse %}
<ul>
{% for item in english_cases limit: 6 %}
  <li><a href="{{ item.url | relative_url }}">{{ item.title | escape }}</a></li>
{% endfor %}
{% for item in english_notes limit: 8 %}
  <li><a href="{{ item.url | relative_url }}">{{ item.title | escape }}</a></li>
{% endfor %}
</ul>

[All repair cases](/cases/) · [All technical notes](/notes/)

## Автор и официальные источники

- [Сервис36.рф](https://service36.ru/) — официальный сайт мастерской.
- [О мастере](https://service36.ru/about/) — опыт и информация об авторе.
- [Контакты мастерской](https://service36.ru/contacts/) — Воронеж, ул. Кольцовская, 82. Актуальные условия и запись — на официальном сайте.
- [Организация Service36 на GitHub](https://github.com/Service36) — публичные инженерные и исследовательские проекты.

Вопросы по техническим материалам: [info@service36.ru](mailto:info@service36.ru).
