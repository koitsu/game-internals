# Wagyan Land 2 (J)

Wagyan Land 2 (Japan).nes

- MD5: 7215636fd56c1e3ef8e65bf0de1a7a2e
- SHA1: 201d0c2a99ecffb438ea8ab49422db7cf3ab1c3f
- SHA256: 55fd42bcf88149870b9b7e71496c3814c0338210b362152539a112cd7c1087c8

## Secrets

No secret that works on the cartridge was found.

### Leftover: stage select and flying scene (switched off)

The first Wagyan Land has button codes on the title for other stages and for a flying scene. Both are still in this game, and so are the three lists of buttons, but nothing reads the lists any more, and the game switches the test mode off again on every picture of the title.
With a changed copy of the game, **A** on the title gives a stage select and **B** gives the flying scene.

## Technical details

Mapper 210, 16x16K PRG, 16x8K CHR. NMI $FA25, RESET $F9B5, IRQ $FB6E.

Status: **read in the code; the leftovers were tried in MesenCE with one changed byte of the ROM.** They cannot be reached in the normal game.

The controllers are read at bank 15 `$FCF6`: `$67` held, `$65` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test mode

- `$03E3` bit 7 is the test mode. Bank 15 `$C6EA` writes 0 to `$03E3` again and again on the title.
- With the bit set: A (`$C887`) goes to the stage select at `$C936` (number in `$0380`), B (`$C801`) sets the mode `$71` to `$0D`, the flying scene. Select on a later screen (bank 8 `$B4D7`) is a test button too.
- MesenCE, with the byte at bank 15 `$C6EB` changed to `$80`: A gave the stage select, B the flying scene. Without the change A did nothing and B started the game.
- The lists of the first game: `$C7DD` Up Down Right Right A B Left Left Down Up B A, `$C7E9` Up Up A Up Up Up B Up, `$C7F1` Down Down A Down Down Down B Down. No instruction that reads them was found.

### Picture viewer

Bank 10 `$A022` is a viewer for the pictures: A and B show other tiles, Select another page, Start a page (`$A19B`) that changes the four colours in `$0180`-`$0183`. It is entry 1 of the bank's table at `$A000`. What starts it was not found.
