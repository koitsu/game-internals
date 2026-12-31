# Akagawa Jirou no Yuurei Ressha (J)

Akagawa Jirou no Yuurei Ressha (Japan).nes

- MD5: 22366bbe87f432a7504620242b84ccff
- SHA1: 70e0c8d49e0d3f474877c7f4747e95d9090986e2
- SHA256: 1055289a673cd6d74b42e00a9bb1dc0facf9e6d32cd9feb5d53f9256cc39952a

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $BFE8, IRQ $C006.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $DFC4. `$11` holds the buttons.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

All checks are for single buttons in menus and in the story.
