# Barker Bill's Trick Shooting (U)

Barker Bill's Trick Shooting (USA).nes

- MD5: fc9ef76585bcc5c64c6f174619136576
- SHA1: e6a8f29ee6f373ac72005a7dce9d407c88ef3afb
- SHA256: a6bbc0ec0bcc1249b7a15cf20338324e79c124483d4b8580010393a6ecd9cb29

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $C4EB, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $C482, bank 3 $C742. Buttons in `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
