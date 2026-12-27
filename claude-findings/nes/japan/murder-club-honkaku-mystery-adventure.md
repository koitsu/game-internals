# Murder Club - Honkaku Mystery Adventure (J)

Murder Club - Honkaku Mystery Adventure (Japan).nes

- MD5: 7436448e677f078c38cbd6201d561be4
- SHA1: bb1fb4700ad1cf83bd32acb640747f2a9d337238
- SHA256: f663106edbf968b78d704960cc7d7a57bb66040eee8b48a0d4655c2341389fe8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $B910, RESET $FD00, IRQ $6CF2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A6F6, bank 7 $C174. Buttons in `$05`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
