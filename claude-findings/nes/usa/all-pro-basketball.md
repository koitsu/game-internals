# All-Pro Basketball (U)

All-Pro Basketball (USA).nes

- MD5: 24887e096d98ef913181bc5c9910c6d4
- SHA1: bd8e7e5da242592c394172e11553ac2297013383
- SHA256: a92ec2fefce5b9ec0051ac4a4ffdbe4ac236641f80b7e666efc2e8119c0b3190

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C26C, RESET $FFD0, IRQ $C2AD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C676. Buttons in `$08`, `$97`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
