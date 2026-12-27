# Over Horizon (J)

Over Horizon (Japan).nes

- MD5: ceac1db1c9c09e5b48018812983d1a26
- SHA1: 943846994d89a5f8d0bffcc7ea829523f71fbc03
- SHA256: 7e69554b4b977abe6b700ad6d0e783662e690dee0a6762828615621697106bc6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C006, RESET $FFB0, IRQ $C003.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CE5C. Buttons in `$8A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
