# Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen (J)

Gimmi a Break - Shijou Saikyou no Quiz Ou Ketteisen (Japan).nes

- MD5: 4f685da34c09355feb54530760b6ea30
- SHA1: 6aad95484dc275d5480bed59e32c8fe8438a43be
- SHA256: ecbd65549e1295ba9213f5f81b4936c0af7c712d591d506023fcc4981a715138

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $FF97, RESET $FF80, IRQ $FF9B.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DC17, bank 7 $DCA2. Buttons in `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen. The game also reads its own quiz controller on $4017 (`$09`, `$0A`).
