# Deadly Towers (U)

Deadly Towers (USA).nes

- MD5: 40522e5bd3268366d009a8fd569268e9
- SHA1: 5954b8e3c45de1eb3c98e2ef4c71d069c078cf79
- SHA256: 9a9a33dfe4f51e66465c323850be66412010b9f6d156ffe2c563c1ddcc1fa1fa

## Secrets

### Test menu of the factory

This needs the keyboard of the Japanese Family BASIC, so it is not possible on a normal NES.

Hold exactly **A + B** on controller 1 while you switch on or press **Reset**, then press a key. There are tests of the ROM, the colours, the sound, the memory and a timer.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 34, 8x16K PRG, no CHR ROM. NMI $FD61, RESET $FCFA, IRQ $FCFA.

Status: **from code.** Nothing was run.

Buttons: `$0A`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 4 $8153: `$0A` = 3, then $817F reads the keyboard. Tables $81E4 and $8234. Without a keyboard the game just starts.
