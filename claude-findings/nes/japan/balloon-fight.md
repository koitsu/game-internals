# Balloon Fight (J)

Balloon Fight (Japan) (En).nes

- MD5: 95aea179ccdd37bc375aa32f8ba817f8
- SHA1: 975613f815824c6ac039f7c82fee292ee62746d5
- SHA256: a7b2539df5ee48ac754c34022fd0429265ff1d6f2f156e70b464ec464efdf404

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C08A, RESET $C000, IRQ $C0ED.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $E76C. Buttons in `$31`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
