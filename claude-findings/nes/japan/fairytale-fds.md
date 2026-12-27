# Fairytale (J) (disk)

Fairytale (Japan).fds

- MD5: f3df9f40b89576e95b6bd463408f59af
- SHA1: 4fa63f1e327ac7d8b6015e5d0d29f9acd4a16b7b
- SHA256: 1757258917ad5767074e9ef5947e6b5a435dfec3bc945ba6a343ac7030b744d7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at file 1 $E9F7, file 1 $EB35. Buttons in `$00`, `$01`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
