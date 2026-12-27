# Tamura Koushou Mahjong Seminar (J)

Tamura Koushou Mahjong Seminar (Japan).nes

- MD5: 9d98dffd418d9d19da088949644643af
- SHA1: 48cc946e5bb6d50effc2efd866de17c2c15fd8d7
- SHA256: 1eac174325da820e2aebefcf47e14f590dba704c923aa1d6f75f1d5c69582969

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $63A8, RESET $FF80, IRQ $FFD0.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$98`, `$9B`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
