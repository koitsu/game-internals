# Dragon Ball 3 - Gokuu Den (J)

Dragon Ball 3 - Gokuu Den (Japan) (Rev 1).nes

- MD5: 0bc3d5d7d1e7f2206ce1c157402ff944
- SHA1: cbec2dfc44ec97928048bce33055fae11314e9f4
- SHA256: 697c14da1378dcc231b836706c075fddd409ef2a7c25828b0062a21832a66be3

Dragon Ball 3 - Gokuu Den (Japan).nes

- MD5: b159f14af626566fe7d7944e9cb751b3
- SHA1: 6baf54dce8714fee91c767d6ce6592067b03c27e
- SHA256: b7f865e4f7e80064982979f16afc659d9607519b8b858482f3d02475fb986c2b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 8x16K PRG, 32x8K CHR. NMI $C1AE, RESET $C0D8, IRQ $C233.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $BB44, bank 7 $DBAA. Buttons in `$4C`, `$4A`, `$0583`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 16, 8x16K PRG, 32x8K CHR. NMI $C1AE, RESET $C0D8, IRQ $C233.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Dragon Ball 3 - Gokuu Den (Japan) (Rev 1).nes`.
