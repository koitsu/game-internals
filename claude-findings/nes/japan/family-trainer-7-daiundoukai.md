# Family Trainer 7 - Daiundoukai (J)

Family Trainer 7 - Daiundoukai (Japan).nes

- MD5: edf040835e93d0ec7cc44a88b3855146
- SHA1: c856d7575600f211b16b349fc86056b81cf32812
- SHA256: f781c089826a064342fc0c77e1c367fc5f2f3e788de13ff79b89bb152453d6af

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $FAA9, RESET $F977, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $903A. Buttons in `$0327`, `$0326`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
