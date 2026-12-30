# Cosmo Police Galivan (J)

Cosmo Police Galivan (Japan).nes

- MD5: 538de962b4db5e175d7eccf8ae09dee7
- SHA1: 3add1213eafe34216e73bc51e02a00d9f8df0858
- SHA256: c1aeaa691c9d5eb9a60e238d9f8af81fd55404693b579aa0e0f79be2618e4463

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0C8, RESET $C000, IRQ $C000.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0E` held, `$06D2` previous. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All button uses that were found are ordinary. Leftover: a stage select on the title with controller 2 (bank 2 $B0B5). It cannot work, because the pad routine always stores 0 for controller 2 ($AE93). The computer in the game asks for a word of four letters; it is MADO (bank 3 $AB5A).
