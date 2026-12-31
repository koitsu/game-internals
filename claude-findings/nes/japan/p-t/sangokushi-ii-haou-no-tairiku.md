# Sangokushi II - Haou no Tairiku (J)

Sangokushi II - Haou no Tairiku (Japan).nes

- MD5: 7c1e5642d923dabe70756bdc42571d27
- SHA1: 3d680aaa357885beda73b324aa6c9683aff1af7d
- SHA256: c339a2f5e76eb098063e4e622a3813a60e1c1aeac673222570a4b9e458091d2a

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $F800, RESET $E000, IRQ $FB2D.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E6DE, bank 15 $F3E2. Buttons in `$81`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 12 $8390 looks up a character in a list of names. The other tests are single buttons in menus.
