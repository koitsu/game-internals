# Hoshi o Miru Hito (J)

Hoshi o Miru Hito (Japan).nes

- MD5: ba8cf13e8d4ccd88609e42d4a76816ad
- SHA1: 6b13d406642c9e86b4197a3ac0a3f555778dd848
- SHA256: f67c78eb14481b20a77a18ca10b13a0b1ccf85fca8d15f8e71fcc3250efe312a

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C023, RESET $C020, IRQ $C020.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CB5C. Buttons in `$17`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
