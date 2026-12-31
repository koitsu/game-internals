# Terra Cresta (J)

Terra Cresta (Japan).nes

- MD5: e265aee6218f2ad24bb195b5d8919f17
- SHA1: 76cefe4898bded04f419718ca7fc6cd2f04f84a3
- SHA256: 3f9d83e682cf3f939d561cd31894013d7659229ebe5047ce46f766bd7aa83070

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C70A, RESET $C494, IRQ $C494.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$18`/`$19` held, `$1C`/`$1D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The selection menu and the editor for formations are ordinary. Leftover: codes on the title (hold A and press Select, Start, Up or Down) at bank 0 $8551, one of them for no loss of lives (`$D1` = 3). The game jumps over them.
