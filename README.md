# Fallout Yesterday 0.7.0: русский перевод / Russian translation

71 873 реплики, меню, предметы, задания, субтитры роликов и биографии персонажей.
Unofficial, free and non-commercial. No program files are included.

## Установка / Install

1. Закройте игру. / Close the game.
2. Сделайте копию папки `data` игры. / Back up the game's `data` folder.
3. Скопируйте содержимое `release` в папку игры (рядом с `fallouty.exe`) с заменой файлов. /
   Copy the contents of `release` into the game folder, next to `fallouty.exe`, replacing files.
4. В настройках игры выберите русский язык. / Choose Russian in the game's options.

Удаление: удалите `patch099.dat` и верните 21 файл из `work/orig` в `data`. /
To remove: delete `patch099.dat` and copy the 21 files from `work/orig` back into `data`.

Для сетевой игры файлы должны быть одинаковыми у всех. / For co-op everyone needs the same files.

## Не переведено / Not translated

Озвучка, надписи на картинках и в роликах, имена готовых персонажей. /
Voices, lettering inside pictures and films, names of the ready-made characters.

## Состав / Contents

| Folder or file | What it is |
|---|---|
| `release/` | ready-to-play files |
| `work/out/` | the translated dialogue, 179 batches (`work/in/` is the English side) |
| `ui_overrides.json`, `ui_edits.json`, `strays.json` | interface corrections |
| `files/` | credits, quotes, slides, biographies, one script |
| `source/` | the game's English text and its own Russian interface text |
| `core_glossary.txt`, `STYLE.md` | names and style rules |
| `work/orig/` | original versions of the 21 replaced files |
| `tools/` | Python scripts |

Rebuild (Python 3): `python tools/build.py`, `python tools/verify.py`, `python tools/install.py`
(`--uninstall` reverses it). The game path is set inside the scripts: `F:/FalloutYesterday-0.7.0/`.

## Права / Rights

Fallout Yesterday belongs to its authors; their own content is under CC BY-NC-SA 4.0.
Fallout and Fallout 2 belong to Bethesda Softworks LLC.
