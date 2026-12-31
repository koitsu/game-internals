# Meikyuu Kumikyoku - Milon no Daibouken (J)

Meikyuu Kumikyoku - Milon no Daibouken (Japan).nes

- MD5: 453374ebe5fc6319efd11641339a6148
- SHA1: c63cde73f561f207b7c3497930609883140bbcdc
- SHA256: 0653c13f4f70961a3241dfe8f8bd7ea1c822f99dcebbebfb6123c6ad436142dc

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $819F, RESET $8000, IRQ $FFF9.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $81E5. Buttons in `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
