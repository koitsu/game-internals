# Heracles no Eikou - Toujin Makyou Den (J)

Heracles no Eikou - Toujin Makyou Den (Japan).nes

- MD5: 0c66d59c5c4e00ca5a99fbe30627ecee
- SHA1: 238424f16f8654ba560eff6eaf3e0a9ec49a3265
- SHA256: c53763cecc83b10f224525fc5122ac62e40c29f4a3e473597b9e50b0c1710a52

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C878, RESET $C840, IRQ $C8B9.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: the controllers are read at bank 6 $B8C2. Buttons in `$CB`, `$8E`, `$16`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list at bank 7 $CB95 is a set of things that you must carry, not a code.
