# Cosmo Police Galivan (J)

Cosmo Police Galivan (Japan).nes

- MD5: 538de962b4db5e175d7eccf8ae09dee7
- SHA1: 3add1213eafe34216e73bc51e02a00d9f8df0858
- SHA256: c1aeaa691c9d5eb9a60e238d9f8af81fd55404693b579aa0e0f79be2618e4463

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0C8, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $AE7E. Buttons in `$0E`, `$06D2`, `$0F`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 2 $B3FB: "HIROMU.YAMAM"
