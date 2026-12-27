# Donkey Kong 3 (World)

Donkey Kong 3 (World).nes

- MD5: 9559cb72f4da3251ab6ab8f12bb6e91c
- SHA1: 9b18bd6609901d694fe82e3f1ad41790442012a9
- SHA256: 0d5438d520859d33c867d596cb081037b8f61f142fd6779341c3b2d87a2dc69d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C08D, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C339. Buttons in `$01`, `$1A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
