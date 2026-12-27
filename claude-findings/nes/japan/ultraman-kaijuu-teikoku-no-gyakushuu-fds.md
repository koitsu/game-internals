# Ultraman - Kaijuu Teikoku no Gyakushuu (J) (disk)

Ultraman - Kaijuu Teikoku no Gyakushuu (Japan) (Disk Writer).fds

- MD5: bbd0ba54490bdbddf97ad6042f6205d2
- SHA1: 1c9e86b169562c4945cafc11b0a3f27f9ddd2944
- SHA256: d2d0828683d1e9daf11b11caeb12f59b3e46131a2fe9648c8cde63da87a8298b

Ultraman - Kaijuu Teikoku no Gyakushuu (Japan).fds

- MD5: 6416ca1ccb02a1608a38fba6c52b3df4
- SHA1: 46476bc8ca96321978a3266bcb0ee307ca22930f
- SHA256: d9b7d07b4b4b7913575ec3dc85cab6e1dd23a9924c3aa39293c16d9c4f3954ef

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 3 $6B58. Buttons in `$56`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Ultraman - Kaijuu Teikoku no Gyakushuu (Japan) (Disk Writer).fds`.
