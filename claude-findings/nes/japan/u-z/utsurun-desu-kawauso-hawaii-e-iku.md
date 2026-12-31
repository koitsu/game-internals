# Utsurun Desu - Kawauso Hawaii e Iku (J)

Utsurun Desu - Kawauso Hawaii e Iku (Japan).nes

- MD5: da9eb3677851244cd33dc879566a22bb
- SHA1: 6ce0bdc5e6f596ba60db980d28f2f07ec1cbed44
- SHA256: 8896f995c0550a8f75bb8ea429ca81bf8df1747ad5fa5beb7184f02f0da8f04b

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E05D, RESET $E000, IRQ $E158.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C18F. Buttons in `$64`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 5 $A06B looks for A + B + Select + Start together and then sets `$CE` = 1, but nothing that reads `$CE` was found, so it seems to have no effect.
