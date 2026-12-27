# Moero TwinBee - Cinnamon Hakase wo Sukue! (J) (disk)

Moero TwinBee - Cinnamon Hakase wo Sukue! (Japan) (Rev 1).fds

- MD5: ea6e2689f84bc0a823ff97ffd3fc0444
- SHA1: 1ad931e533a6d538556fa0e2b157486c5a1699ed
- SHA256: 701972de28a61624657f6a50da76630018008a6c89e343c9dd63a0194b1e17ab

Moero TwinBee - Cinnamon Hakase wo Sukue! (Japan).fds

- MD5: 6fc4791544a49a07ff71634666b20b6f
- SHA1: 64b5fa6d0fd831ed8cb75bdebcb8ac06b4842ee7
- SHA256: 5f42e070db814f1ae3bbe4d219130cf4c2e071e83f28c06a9f6a092c17b82ba8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 0 $75CC. Buttons in `$F5`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Famicom Disk System image, 2 sides. No mapper.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Moero TwinBee - Cinnamon Hakase wo Sukue! (Japan) (Rev 1).fds`.
