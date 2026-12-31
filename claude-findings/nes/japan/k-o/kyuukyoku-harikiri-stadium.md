# Kyuukyoku Harikiri Stadium (J)

Kyuukyoku Harikiri Stadium (Japan).nes

- MD5: 9ec9e0b9938998b719c9dab4a07d0785
- SHA1: 244968b87e56ea40794be4cafc53d73856adffb5
- SHA256: 02054ad883d7ae0879790d1f9d17233b69b713f186f44afbe7a36efd1b990ced

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $E4F3, RESET $F71C, IRQ $E5C5.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$3A`/`$3B` held, `$3D` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The routine at bank 7 $F7A8 checks at Reset whether all four directions are held on controller 2 and sets `$70` = 3, a test for the makers: in MesenCE the screen stayed blue. A normal controller cannot do that. The same check is in Heisei Gannen Ban, where it starts a memory test. The code for extra points of that version is not in this one.
