# Space Shadow (J)

Space Shadow (Japan).nes

- MD5: 99a6653123dd9c50ed49da152ccc97da
- SHA1: 4f51c7a408c7377f89168e4d1a3ee76c8f5d96d5
- SHA256: f0898602877829bf36f3f6ebc2abd1a8801eeeeef14b5970f321cd40f5524bb4

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 70, 4x16K PRG, 16x8K CHR. NMI $C195, RESET $C002, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $C0C4, bank 3 $C173. Buttons in `$00`, `$01`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
