# Uchuusen Cosmo Carrier (J)

Uchuusen Cosmo Carrier (Japan).nes

- MD5: 5a73809501fa6d798b93cd7ba072ef76
- SHA1: ad669584776c76f3565ade1c1241778a8c7605a9
- SHA256: 6106f6a1cb640b0d4934dab33d5b3a6d6a5bd1155fc1aecfd49db071ea498827

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 78, 8x16K PRG, 16x8K CHR. NMI $C2C0, RESET $C075, IRQ $C400.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D068. Buttons in `$0504`, `$AC`, `$A7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 7 $C04B is a small test of the makers: Select goes through the numbers 0 to 20, probably sounds. Nothing calls it, so a player cannot use it.
