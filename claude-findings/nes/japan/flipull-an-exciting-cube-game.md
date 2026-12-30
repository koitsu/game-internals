# Flipull - An Exciting Cube Game (J)

Flipull - An Exciting Cube Game (Japan) (En).nes

- MD5: 88af25d58f6fa6c263bf4f23ff5cbfb2
- SHA1: 7b51fa2f73e563f552468fcaa4dc277845535771
- SHA256: 6d4234799431561ebe56d38c9960255d14cc6f8667737842c5032794bc029868

Flipull - An Exciting Cube Game (Japan) (En) (Rev 1).nes

- MD5: c11be7fcec218efa66cce490c9b7cde2
- SHA1: 93334a2d60d4455036ed7f7c4d0bfa1187e5bc6a
- SHA256: a669eb25a530c6b36004c5305ec253395a1787268aa66fdcdd9a4ad25c6e0106

## Secrets

### Stage select

1. On the title screen press **Down, Left, Right, Up, A, Right, Down, B, Up, Left**.
2. Press **Start**.
3. A screen with STAGE SELECT and a number appears.

It is the same in both versions of the game.

Confirmed: tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8059, RESET $8000, IRQ $80AE.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $8201. new `$F5`, held `$F3`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: hidden game mode

On the title screen press **Down, Left, Right, Up, A, Right, Down, B, Up, Left**, then **Start** ($85D1, table $85EA). The game goes to state 7 instead of 6 ($82AB):
a screen ($85F4) that starts from the number in `$0120`. From code only I think it is a **stage select or the stage editor's screen**; I did not follow it to the end.

The two versions (first release and Rev 1) are the same here.

Seen in MesenCE (26 December 2026): after the code and Start the screen says **STAGE SELECT** with a number. It is not the editor.
