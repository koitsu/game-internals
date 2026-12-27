# Famicom Jump - Eiyuu Retsuden (J)

Famicom Jump - Eiyuu Retsuden (Japan).nes

- MD5: 8d8f6600197f0f4e9f92c5ef72ec9b9d
- SHA1: fc99b28e592abd17af7d9f4cc0a5f0f12442888b
- SHA256: 976e9b665a274b05ad7fb3d179226ea9b8ab1f584a8f08c21ede1e716c617dc1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 16x16K PRG, 16x8K CHR. NMI $C30C, RESET $C259, IRQ $C3B0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $A6C1, bank 15 $D673. Buttons in `$62`, `$60`, `$05CE`, `$05CF`, `$61`, `$63`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
