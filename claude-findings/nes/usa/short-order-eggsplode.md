# Short Order + Eggsplode! (U)

Short Order + Eggsplode! (USA).nes

- MD5: bada8b1e8483ac6293af91be331138a2
- SHA1: 197ebd6c2cd570272e81c13232eaa417c98315a3
- SHA256: 02edf1fdf1097641bf941c0aa93f06c13513c087cc3ea328a0e5c4a33b531b84

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 4x16K PRG, 4x8K CHR. NMI $C4AF, RESET $FFB0, IRQ $C4EE.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $C5BA, bank 3 $C632. Buttons in `$11`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
