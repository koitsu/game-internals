# Royal Blood (J)

Royal Blood (Japan).nes

- MD5: 864fdd02b4958ced1fc1a8540c238c64
- SHA1: f3e264ec64a5160ebcca7dea346bc63a853153d0
- SHA256: 0ae0a1a14e1784a3bcc82dbc297bc297dd14e577e072d0fb0a2df2bd4e82cd1d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 5, 16x16K PRG, 32x8K CHR. NMI $F60C, RESET $F500, IRQ $FE9C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $F9C1. Buttons in `$95`, `$96`, `$97`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
