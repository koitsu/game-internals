# Urusei Yatsura - Lum no Wedding Bell (J)

Urusei Yatsura - Lum no Wedding Bell (Japan).nes

- MD5: bd3a773a99993563df93b1df357cddb0
- SHA1: 811eea6dfac344557f65f3adbb5f8d57d5691be5
- SHA256: ac85b4ddfa5f7aa003123d557231cdc8a520fdb51c2bd2d78024903b00e1fecb

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 87, 2x16K PRG, 4x8K CHR. NMI $81C9, RESET $8000, IRQ $8375.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 1 `$E4EE`: `$20`, `$21` (controllers 1 and 2; the second when `$19` is odd). Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. Start pauses (`$B5`).
