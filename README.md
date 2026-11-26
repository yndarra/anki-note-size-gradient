# Note Size Gradient (Anki add-on)

A fork of [Note Size](https://github.com/Aleks-Ya/note-size-anki-addon) by Alexey Yablokov ([AnkiWeb 1188705668](https://ankiweb.net/shared/info/1188705668)), licensed under GPL-3.0 like the original.

What is different from the original:
- **Gradient colors.** The size button color blends smoothly between color levels instead of jumping in steps. Each level's color sits at its Min Size; between two levels the color is blended on a logarithmic scale (the same formula as the [Deck Size Column](https://github.com/yndarra/anki-deck-size-column) add-on, so both look alike). Config → Editor → *Smooth gradient between levels* turns it off.
- **New default palette**, matching Deck Size Column: grey up to 1 KB, then grey → green (10 KB) → yellow (30 KB) → orange (100 KB) → red (1 MB) → purple (10 MB).
- **Bug fix:** after a media sync, a media file not used by any note (orphan) raised `KeyError` ("Anki has encountered a problem"). Now it is ignored, and all unknown files are looked up in a single pass over the notes instead of one full pass per file. Errors in this step no longer show a crash dialog.
- Tested with Anki 26.09.

**Install:** download `note_size_gradient.ankiaddon` from Releases and open it in Anki (Tools → Add-ons → Install from file). **Disable the original Note Size** first, otherwise both add buttons and columns.

---

# Note Size Gradient (RU)

Форк [Note Size](https://github.com/Aleks-Ya/note-size-anki-addon) (автор Alexey Yablokov), лицензия GPL-3.0, как у оригинала.
- Цвет кнопки размера плавно перетекает между уровнями (градиент по логарифму размера, как в Deck Size Column); выключается в настройках.
- Палитра как в Deck Size Column: серый до 1 КБ → зелёный 10 КБ → жёлтый 30 КБ → оранжевый 100 КБ → красный 1 МБ → фиолетовый 10 МБ.
- Исправлен вылет после синхронизации медиа из-за файла, на который не ссылается ни одна заметка.
- Перед установкой выключи оригинальный Note Size.

---

The original README follows.

# Note Size Anki addon

An addon for [Anki](https://apps.ankiweb.net) flashcard program 
that shows sizes of collection and individual notes including attached files (images, audios, videos, etc.).

See [User Manual](docs/user-manual.md) for details.

Screenshots:

![](https://raw.githubusercontent.com/Aleks-Ya/note-size-anki-addon/main/docs/images/collection-size.png)
![](https://raw.githubusercontent.com/Aleks-Ya/note-size-anki-addon/main/docs/images/edit-note.png)
![](https://raw.githubusercontent.com/Aleks-Ya/note-size-anki-addon/main/docs/images/notes-size.png)
![](https://raw.githubusercontent.com/Aleks-Ya/note-size-anki-addon/main/docs/images/open-config.png)

## Links

- [Addon page](https://ankiweb.net/shared/info/1188705668)
- [User Manual](docs/user-manual.md)
- [Developer Manual](docs/developer-manual.md)

## Quality metrics

[![Unit-tests (Linux)](https://github.com/Aleks-Ya/note-size-anki-addon/actions/workflows/unit-tests-linux.yml/badge.svg)](https://github.com/Aleks-Ya/note-size-anki-addon/actions/workflows/unit-tests-linux.yml)
[![Unit-tests (Windows)](https://github.com/Aleks-Ya/note-size-anki-addon/actions/workflows/unit-tests-windows.yml/badge.svg)](https://github.com/Aleks-Ya/note-size-anki-addon/actions/workflows/unit-tests-windows.yml)
[![Unit-tests (MacOS)](https://github.com/Aleks-Ya/note-size-anki-addon/actions/workflows/unit-tests-mac.yml/badge.svg)](https://github.com/Aleks-Ya/note-size-anki-addon/actions/workflows/unit-tests-mac.yml)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=Aleks-Ya_note-size-anki-addon&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=Aleks-Ya_note-size-anki-addon)
[![Coverage](https://sonarcloud.io/api/project_badges/measure?project=Aleks-Ya_note-size-anki-addon&metric=coverage)](https://sonarcloud.io/summary/new_code?id=Aleks-Ya_note-size-anki-addon)
