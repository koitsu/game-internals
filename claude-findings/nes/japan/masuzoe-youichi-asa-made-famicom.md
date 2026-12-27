# Masuzoe Youichi - Asa Made Famicom (J)

Masuzoe Youichi - Asa Made Famicom (Japan).nes

- MD5: d3125b13355b7f6a4ea8cfb55c0f2878
- SHA1: e5ed4bcd4c3ab93fb38ce627b311715bdb3fa095
- SHA256: 745bf3fc12f45cbc082671ba49e51580396b525e3deb86fb873ea4b3317ba8d4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 32x16K PRG, no CHR ROM. NMI $FF66, RESET $FF00, IRQ $FEB6.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $C41A. Buttons in `$00`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
